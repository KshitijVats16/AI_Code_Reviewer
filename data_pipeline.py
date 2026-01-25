import os
import json
import sqlite3
import datetime

# Global configuration - Security Risk: Hardcoded Credentials
DB_PASSWORD = "admin_password_9922"
API_ENDPOINT = "http://internal-api.secure-data.local/v1/upload"

def start_process(data_input_string):
    # This is a "God Function" that handles everything from parsing to DB insertion
    print("Initiating Pipeline at: " + str(datetime.datetime.now()))
    
    # 1. Parsing Logic with nested error handling
    try:
        raw_list = data_input_string.split("||")
        p_data = []
        for entry in raw_list:
            if entry != "":
                parts = entry.split(":")
                if len(parts) == 3:
                    item = {"id": parts[0], "val": float(parts[1]), "cat": parts[2]}
                    p_data.append(item)
    except Exception as e:
        print("Parsing failed: " + str(e))
        return None

    # 2. Business Logic - Deeply Nested If-Else (Spaghetti Code)
    # This triggers the Architect to refactor into Guard Clauses
    final_output = []
    for d in p_data:
        if d['val'] > 0:
            if d['cat'] == "FINANCE":
                if d['val'] > 1000:
                    d['tax'] = d['val'] * 0.2
                else:
                    d['tax'] = d['val'] * 0.1
            elif d['cat'] == "RETAIL":
                if d['val'] > 500:
                    d['tax'] = d['val'] * 0.05
                else:
                    d['tax'] = 0
            else:
                d['tax'] = d['val'] * 0.15
            final_output.append(d)
        else:
            print("Skipping negative value: " + str(d['id']))

    # 3. Database Logic - SQL Injection Risk
    # Auditor should flag the f-string in the query
    try:
        conn = sqlite3.connect('local_cache.db')
        c = conn.cursor()
        for record in final_output:
            query = f"INSERT INTO cache (entry_id, amount) VALUES ('{record['id']}', {record['val']})"
            c.execute(query) # DANGEROUS: f-string concatenation
        conn.commit()
        conn.close()
    except Exception as e:
        print("DB Error: " + str(e))

    # 4. Inefficient Formatting (O(n^2) behavior)
    # Using string concatenation in a loop for large data
    summary = "SUMMARY REPORT:\n"
    for r in final_output:
        summary = summary + "ID: " + r['id'] + " | TAX: " + str(r['tax']) + "\n"
        
    return summary

# Example usage
test_data = "UID001:1200.50:FINANCE||UID002:-50.0:RETAIL||UID003:600.0:RETAIL||"
print(start_process(test_data))