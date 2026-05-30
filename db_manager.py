from pymongo import MongoClient
from datetime import datetime

# =====================================================================
# PASTE LINK MONGODB KAMU DI SINI (Di dalam tanda kutip)
# PENTING: Pastikan tulisan <password> sudah diganti dengan password aslimu!
# =====================================================================
MONGO_URI = "mongodb+srv://fayalahw:fayalahw17@cluster0.l0nv6f4.mongodb.net/?appName=Cluster0"

# Buka Koneksi ke MongoDB
try:
    client = MongoClient(MONGO_URI)
    db = client["ai_finance"]
    transactions_collection = db["transactions"]
    print("✅ Berhasil terhubung ke MongoDB!")
except Exception as e:
    print(f"❌ Gagal terhubung ke MongoDB: {e}")

def get_all_transactions():
    """Mengambil semua data keuangan dari MongoDB"""
    transactions = []
    try:
        docs = transactions_collection.find().sort("date", -1)
        for doc in docs:
            t_data = doc
            t_data['id'] = str(doc['_id']) 
            del t_data['_id'] 
            transactions.append(t_data)
    except Exception as e:
        print(f"Error membaca MongoDB: {e}")
        
    return transactions

def add_transaction(t_type, amount, category, date, description):
    """Menambah data keuangan baru ke MongoDB"""
    try:
        new_transaction = {
            "type": t_type,
            "amount": float(amount),
            "category": category,
            "date": date,
            "description": description,
            "timestamp": datetime.now()
        }
        transactions_collection.insert_one(new_transaction)
        return True
    except Exception as e:
        print(f"Error menulis ke MongoDB: {e}")
        return False