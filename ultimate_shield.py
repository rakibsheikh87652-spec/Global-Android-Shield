import requests
import os
from datetime import datetime

# ১. প্রফেশনাল কনফিগারেশন - বিশ্বের সেরা ব্ল্যাকলিস্ট সোর্স
SOURCES = [
    "https://raw.githubusercontent.com/StevenBlack/hosts/master/hosts", # Adware + Malware
    "https://openphish.com/feed.txt", # Phishing
    "https://raw.githubusercontent.com/Stallion7/Malicious_Domains/master/malicious_domains.txt" # Bad Domains
]

def build_ultimate_shield():
    print("--- 🛡️ Building Your Android Security Fortress ---")
    unique_threats = set()
    
    # ২. গ্লোবাল ডাটা সংগ্রহ করা
    for url in SOURCES:
        try:
            print(f"Syncing with Global Database: {url[:30]}...")
            response = requests.get(url, timeout=15)
            if response.status_code == 200:
                # ডোমেইনগুলো ক্লিন করা এবং লিস্টে যোগ করা
                lines = response.text.splitlines()
                for line in lines:
                    if line and not line.startswith("#"):
                        # এটি হোস্ট ফাইল ফরম্যাটে ক্লিন করে
                        domain = line.split()[-1]
                        unique_threats.add(domain)
        except:
            print(f"⚠️ Could not sync with {url[:20]}. Skipping...")

    # ৩. অ্যান্ড্রয়েড এবং পিসির জন্য অভেদ্য 'Hosts' ফাইল তৈরি
    try:
        with open("android_shield_hosts.txt", "w") as shield:
            shield.write(f"# Ultimate Android Shield - Created: {datetime.now()}\n")
            shield.write("# Block all connections to known hackers\n")
            shield.write("127.0.0.1 localhost\n\n")
            
            for domain in sorted(unique_threats):
                if "." in domain:
                    shield.write(f"0.0.0.0 {domain}\n")
        
        print(f"\n✅ SUCCESS! {len(unique_threats)} Doors are now CLOSED for hackers.")
        print("📁 File Ready: android_shield_hosts.txt")
        print("\n--- 📱 How to apply this to Android? ---")
        print("1. Transfer 'android_shield_hosts.txt' to your phone.")
        print("2. Use an app like 'AdAway' or 'DNS66' to import this file.")
        print("3. Your phone will now act as a physical firewall!")

    except Exception as e:
        print(f"❌ Error building shield: {e}")

if __name__ == "__main__":
    build_ultimate_shield()
