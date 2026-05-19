from app import mongo
from datetime import datetime
from bson import ObjectId

class Report:
    collection = "history"

    @staticmethod
    def create_report(data):
        """
        Creates a report in the 'history' collection.
        """
        report_data = {
            "user_id": data.get("user_id"),
            "plant_name": data.get("plant_name", "Unnamed Plant"),
            "plant": data.get("plant"),
            "disease": data.get("disease"),
            "severity": data.get("severity"),
            "treatment": data.get("treatment"),
            "prevention": data.get("prevention"),
            "best_practices": data.get("best_practices"),
            "confidence": data.get("confidence"),
            "image": f"uploads/{data.get('image_name')}",
            "date": datetime.utcnow()
        }
        result = mongo.db[Report.collection].insert_one(report_data)
        return result.inserted_id

    @staticmethod
    def get_user_reports(user_id, filters=None):
        query = {"user_id": user_id}
        if filters and filters.get('status'):
            if filters['status'] == 'Healthy':
                query['$or'] = [
                    {'disease': {'$regex': 'healthy', '$options': 'i'}},
                    {'severity': 'Low'}
                ]
            elif filters['status'] == 'Diseased':
                query['$and'] = [
                    {'disease': {'$not': {'$regex': 'healthy', '$options': 'i'}}},
                    {'severity': {'$ne': 'Low'}}
                ]
                
        return list(mongo.db[Report.collection].find(query).sort("date", -1))

    @staticmethod
    def get_report_by_id(report_id):
        return mongo.db[Report.collection].find_one({"_id": ObjectId(report_id)})

    @staticmethod
    def delete_report(report_id):
        return mongo.db[Report.collection].delete_one({"_id": ObjectId(report_id)})

    @staticmethod
    def get_stats(user_id):
        reports = list(mongo.db[Report.collection].find({"user_id": user_id}))
        total = len(reports)
        
        # Debug print to check actual values in console
        print(f"--- Debug: Report Diagnostic Values for User {user_id} ---")
        for r in reports:
            print(f"Disease: '{r.get('disease')}', Severity: '{r.get('severity')}'")
        
        # New Logic: Healthy if disease is 'Healthy' OR severity is 'Low'
        healthy = sum(1 for r in reports if 
                     "healthy" in r.get('disease', '').lower() or 
                     r.get('severity', '').lower() == 'low')
        
        diseased = total - healthy
        
        print(f"Calculated Stats -> Total: {total}, Healthy (Low Severity): {healthy}, Diseased: {diseased}")
        print("---------------------------------------------------")
        
        return {
            "total": total,
            "healthy": healthy,
            "diseased": diseased
        }

    @staticmethod
    def get_disease_distribution(user_id):
        """ Returns counts of each disease type for pie chart """
        reports = list(mongo.db[Report.collection].find({"user_id": user_id}))
        diseases = [r.get('disease', 'Unknown') for r in reports]
        from collections import Counter
        counts = Counter(diseases)
        return {
            "labels": list(counts.keys()),
            "values": list(counts.values())
        }

    @staticmethod
    def get_history_stats(user_id):
        """ Returns aggregated counts by month for charts """
        reports = list(mongo.db[Report.collection].find({"user_id": user_id}))
        history = {}
        for r in reports:
            month = r['date'].strftime('%b')
            if month not in history:
                history[month] = {"healthy": 0, "diseased": 0}
            if r['disease'] == 'Healthy':
                history[month]['healthy'] += 1
            else:
                history[month]['diseased'] += 1
        
        # Sort months
        month_order = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
        sorted_history = {m: history[m] for m in month_order if m in history}
        return sorted_history
