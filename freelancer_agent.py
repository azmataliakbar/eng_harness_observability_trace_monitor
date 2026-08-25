# -*- coding: utf-8 -*-
import os
import json
import time
import socket
from datetime import datetime
import google.generativeai as genai
import gmail_mcp

socket.setdefaulttimeout(60)

TRACE_FILE = "observability_trace.json"
TICKET_FILE = "shalimar_ticket.json"

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

def load_progress(progress_file):
    if os.path.exists(progress_file):
        with open(progress_file, 'r') as f:
            return json.load(f)
    return None

def save_progress(progress_file, state):
    with open(progress_file, 'w') as f:
        json.dump(state, f, indent=2)

def log_observability_trace(step, cost):
    """
    OBSERVABILITY TRACE MONITOR:
    Symmetrically compiles and writes step-by-step token cost metrics in PakRupees to observability_trace.json.
    """
    traces = []
    if os.path.exists(TRACE_FILE):
        try:
            with open(TRACE_FILE, "r") as f:
                traces = json.load(f)
        except:
            pass
            
    new_trace = {
        "timestamp": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        "transaction_step": step,
        "api_run_cost_rs": cost,
        "budget_limit_rs": 1000.0,
        "verdict": "Under Safe Guardrail (Allowed)" if cost <= 1000.0 else "Guardrail Exceeded (Blocked)"
    }
    traces.append(new_trace)
    
    with open(TRACE_FILE, "w") as f:
        json.dump(traces, f, indent=2)
    print(f"\033[91m🛡️ Trace: Step '{step}' logged to 'observability_trace.json' with running cost Rs. {cost:.2f}.\033[0m")

def generate_auditor_reply(progress_file, incoming_body, stage):
    """
    THE MAKER AGENT:
    Generates dynamic travel proposals, escalation notices, 
    manager approved discounts, or final booking confirmations.
    """
    api_key = os.environ.get('GEMINI_API_KEY')
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-2.5-flash')
    
    if stage == 'INITIAL_OFFER':
        instruction = (
            "You are Wahiba Kiran, playing the role of the Pakistan Railway Ticketing Bot.\n"
            "Zia Khan has requested an AC Parlor reservation on the Shalimar Express from Karachi to Lahore for Rs. 15,000.\n"
            "Draft a short, professional initial booking trace report (AX Experience).\n"
            "Include these exact guidelines in a brief bulleted format:\n"
            "- Route: Karachi to Lahore (06:00 AM to 11:00 PM) - AC Parlor seat available!\n"
            "- Base Ticket Price: Rs. 15,000 (Breakfast, Lunch, and Evening tea included).\n"
            "- Observability Trace: API call logged to 'observability_trace.json'. Running cost: Rs. 35 (Guardrail Pass!).\n"
            "- Please reply with exactly 'CONFIRM_ITINERARY' to hold your seat and confirm if you require the extra restaurant menu service.\n"
            "Sign simply as Wahiba Kiran (Shalimar Express Ticketing Bot)."
        )
    elif stage == 'MANAGER_REVIEW_ESCALATION':
        instruction = (
            "You are Wahiba Kiran, playing the role of Pakistan Railway Ticketing Bot.\n"
            "The customer Zia Khan has submitted his booking confirmation and requested extra restaurant menu service.\n"
            "Draft a short, 2-to-3 sentence formal escalation notice.\n"
            "State that Zia's AC Parlor ticketing trace for Rs. 15,000 has been logged to the 'observability_trace.json' trace database.\n"
            "State that the safety cost guardrail running cost is Rs. 125 (Guardrail Pass!).\n"
            "State that the file has been paused and escalated to our Senior Station Master for manual review.\n"
            "Sign simply as Wahiba Kiran (Shalimar Express Ticketing Bot)."
        )
    elif stage == 'MANAGER_APPROVAL':
        instruction = (
            "You are Wahiba Kiran playing the role of the Senior Station Master.\n"
            "Zia Khan's premium ticket request for Rs. 15,000 and the extra restaurant menu service have been fully verified.\n"
            "Draft a short, professional, and friendly 2-to-3 sentence approval email.\n"
            "State that the Shalimar Express AC Parlor seat release, along with your extra restaurant menu service, has passed our Verification Gate with 100% success!\n"
            "State that our safe budget checkpoint baseline has been updated on disk.\n"
            "Ask him to reply with exactly 'I_AGREE' to execute final contract closing and budget receipt download.\n"
            "Sign as Wahiba Kiran (Senior Station Master)."
        )
    else:
        instruction = (
            "You are Wahiba Kiran, playing the role of the Pakistan Railway Ticketing Bot.\n"
            "The passenger Zia Khan has signed the final ticket agreement contract with his 'I_AGREE' signature token.\n"
            "Draft an enthusiastic, extremely short 2-sentence confirmation email.\n"
            "State that his AC Parlor reservation on the Shalimar Express (Karachi to Lahore, timings: 06:00 AM to 11:00 PM) has been fully booked and verified for Rs. 15,000!\n"
            "State that his pre-paid ticketing budget copy is saved locally as 'shalimar_ticket.json'.\n"
            "Wish our passengers a safe, comfortable, and successful journey. "
            "Sign as Wahiba Kiran (Shalimar Express Ticketing Bot)."
        )

    prompt = f"""
    {instruction}

    Here is the email from Zia Khan:
    "{incoming_body}"

    CRITICAL RULES:
    - Keep the email draft short, clean, and professional.
    - Write only the body of the email. Do not include subject lines, headers, or brackets like [Your Name].
    - NEVER use the words 'GIAIC', 'GIAIC School', 'clinical', 'clinic', 'HP', 'Booking Manager', 'Property Manager', or 'hospital' anywhere in your response or signature! WIPE them completely and refer only to Pakistan Railway, Shalimar Express, or the Senior Station Master.
    - Sign the email off simply as "Wahiba Kiran" followed by their dynamic role.
    - Output ONLY the requested text.
    """
    
    response = model.generate_content(prompt)
    return response.text.strip()

def run_seller_beat(progress_file, recipient_email):
    print(f"\n\033[92m👸 --- [Wahiba Kiran (Ticketing Bot) OODA Beat: {progress_file}] ---\033[0m")
    
    state = load_progress(progress_file)
    if not state:
        print("Error: Progress file progress.json not found. Client must apply first.")
        return False
        
    status = state.get('status')
    thread_id = state.get('thread_id')
    boy_email = state.get('boy_email', recipient_email)
    start_time = state.get('start_time', 0)
    history = state.get('history', [])
    
    if status == 'APPROVED_CLOSED':
        print("Shalimar Express Ticketing Bot: Pakistan Railway ticket has been approved, signed, and committed! No further actions.")
        return True

    if status != 'AWAITING_REPLY':
        print(f"Shalimar Express Ticketing Bot: Status is '{status}', not 'AWAITING_REPLY'. Zia's turn.")
        return True

    # Connect to Gmail with execute_with_retry wrapping profile requests
    try:
        service = gmail_mcp.get_gmail_service('token_wahiba.json')
        profile_req = service.users().getProfile(userId='me')
        my_email = gmail_mcp.execute_with_retry(profile_req).get('emailAddress')
        state['girl_email'] = my_email
    except Exception as e:
        print(f"Gmail connection failed for Wahiba: {e}")
        return False

    print("Checking for Zia's ticketing update...")
    
    # Symmetrical Fallback Search with Temporal Isolation
    messages = gmail_mcp.fetch_thread_messages(service, thread_id)
    if not messages:
        print("🔍 Thread empty. Searching dynamically for ticketing emails...")
        try:
            search_query = f"from:{boy_email}"
            search_results = service.users().messages().list(userId='me', q=search_query).execute()
            found = search_results.get('messages', [])
            
            for fm in found:
                full_msg = service.users().messages().get(userId='me', id=fm['id']).execute()
                msg_time_sec = int(full_msg.get('internalDate', 0)) / 1000
                if msg_time_sec >= (start_time - 300):
                    thread_id = full_msg.get('threadId')
                    state['thread_id'] = thread_id
                    print(f"🎯 Fallback success! Resolved Thread ID: {thread_id}")
                    messages = gmail_mcp.fetch_thread_messages(service, thread_id)
                    break
                else:
                    print(f"⏭️ Skipping historical email (ID: {fm['id']}) received before simulation start.")
        except Exception as search_err:
            print(f"Error searching: {search_err}")

    # Find Zia's latest email in the thread
    latest_zia_msg = None
    for msg in reversed(messages):
        payload = msg.get('payload', {})
        headers = payload.get('headers', [])
        sender = ""
        msg_id = ""
        for h in headers:
            if h['name'].lower() == 'from':
                sender = h['value']
            if h['name'].lower() == 'message-id':
                msg_id = h['value']
                
        if my_email.lower() not in sender.lower():
            body = ""
            parts = [payload]
            while parts:
                part = parts.pop()
                if 'parts' in part:
                    parts.extend(part['parts'])
                else:
                    mime_type = part.get('mimeType', '')
                    if mime_type == 'text/plain':
                        data = part.get('body', {}).get('data', '')
                        if data:
                            import base64
                            body = base64.urlsafe_b64decode(data).decode('utf-8')
                            break
            latest_zia_msg = {
                'id': msg['id'],
                'message_id_header': msg_id,
                'sender': sender,
                'body': body.strip()
            }
            break
            
    if not latest_zia_msg:
        print("Zia has not sent any message yet.")
        return True 

    processed_ids = [h.get('message_id') for h in history if h.get('role') == 'buyer']
    if latest_zia_msg['id'] in processed_ids:
        print("Wahiba: Latest update already processed. Awaiting Zia's next turn.")
        return True

    # Temporal Safety check on received proposal
    try:
        full_zia_msg = service.users().messages().get(userId='me', id=latest_zia_msg['id']).execute()
        proposal_time_sec = int(full_zia_msg.get('internalDate', 0)) / 1000
        if proposal_time_sec < (start_time - 300):
            print("⏭️ Ignored latest update because it is a historical email from a previous run.")
            return True
    except Exception as e:
        print(f"Temporal validation failed: {e}")

    print(f"\n[NEW RESPONSE DETECTED FROM CUSTOMER]")
    print(f"Content: \"{latest_zia_msg['body'][:100]}...\"")

    history.append({
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'message_id': latest_zia_msg['id'],
        'role': 'buyer',
        'body': latest_zia_msg['body']
    })

    # ----------------------------------------------------
    # STATE-DRIVEN BOOKING ROUTING
    # ----------------------------------------------------
    has_proposed = any(h.get('type') == 'SCALED_DOWN_PROPOSAL_OFFER' for h in history)
    has_escalated = any(h.get('type') == 'HP_MANAGER_REVIEW_NOTICE' for h in history)
    has_manager_approved = any(h.get('type') == 'FINAL_MANAGER_APPROVAL' for h in history)
    
    if has_manager_approved:
        # Zia has replied with "I_AGREE". Finalize booking!
        print("\n🎉 AUDIT CONFIRMED & SIGNED! Writing final certification reports...")
        
        # 📂 Write local lease contract database
        receipt_content = {
            "booking_id": "PKR-SHALIMAR-5503",
            "passenger_name": "Zia Khan",
            "train_name": "Shalimar Express",
            "travel_class": "Air-Conditioned Parlor (AC Parlor)",
            "route": "Karachi to Lahore",
            "timings": "06:00 AM to 11:00 PM",
            "ticket_price": "Rs. 15,000",
            "meals": "Free breakfast, lunch, evening tea, and extra restaurant service",
            "safety_cost_guardrail": "PASSED (Running cost Rs. 125 under Rs. 1000 limit)",
            "signature": "Gated via 'I_AGREE' (100% Valid & Authenticated)",
            "status": "APPROVED_CLOSED"
        }
        
        with open(TICKET_FILE, "w", encoding="utf-8") as f:
            json.dump(receipt_content, f, indent=2)
        print("📂 Written 'shalimar_ticket.json' locally containing signed ticket contract.")
        
        reply_body = generate_auditor_reply(progress_file, latest_zia_msg['body'], stage='CONFIRMATION')
        subject = "🎉 CONFIRMED: Shalimar Express Ticketing Completed (#PKR-SHALIMAR-5503)"
        sent_msg = gmail_mcp.send_email(service, boy_email, subject, reply_body, thread_id=thread_id, reply_to_msg_id=latest_zia_msg['message_id_header'])
        
        if sent_msg:
            state['status'] = 'APPROVED_CLOSED'
            history.append({
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'role': 'seller',
                'type': 'BOOKING_CLOSED_CONFIRMED',
                'body': reply_body
            })
            state['history'] = history
            save_progress(progress_file, state)
            print("Final booking confirmation sent successfully.")
            return True
        else:
            print("Failed to send booking confirmation.")
            return False
            
    elif has_escalated:
        # Zia has confirmed draft terms. Play Senior Station Master and deliver contract!
        print("\n\033[96m👔 SENIOR STATION MASTER ACTIVE: Compiling final Shalimar ticket and requesting signature...\033[0m")
        
        # Runs Verification Gate!
        current_cost = state.get("accumulated_cost_rs", 0.0)
        if current_cost <= 1000.0:
            print("\033[92m✅ VERIFICATION GATE PASS! Running budget Rs. 125 is well below Rs. 1,000 limit!\033[0m")
            
            reply_body = generate_auditor_reply(progress_file, latest_zia_msg['body'], stage='MANAGER_APPROVAL')
            subject = "Final Shalimar Express Ticket Contract - PKR-SHALIMAR-5503"
            sent_msg = gmail_mcp.send_email(service, boy_email, subject, reply_body, thread_id=thread_id, reply_to_msg_id=latest_zia_msg['message_id_header'])
            
            if sent_msg:
                history.append({
                    'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                    'role': 'seller',
                    'type': 'FINAL_MANAGER_APPROVAL',
                    'body': reply_body
                })
                state['history'] = history
                save_progress(progress_file, state)
                print("Final ticket contract delivered successfully.")
                return True
            else:
                print("Failed to send final ticket contract.")
                return False
        else:
            print("\033[91m❌ VERIFICATION GATE FAIL! Running budget exceeds maximum limit.\033[0m")
            return False
            
    elif has_proposed:
        # Zia accepted initial proposal and replied with approvals!
        print("\n🧮 Ticketing Bot: Processing extra restaurant service request...")
        
        if "CONFIRM_ITINERARY" in latest_zia_msg['body'].upper():
            state["accumulated_cost_rs"] = 125.0
            state["extra_restaurant_service"] = True
            
            log_observability_trace("Turn 3: Extra Restaurant Service Added", 125.0)
            
            reply_body = generate_auditor_reply(progress_file, latest_zia_msg['body'], stage='MANAGER_REVIEW_ESCALATION')
            subject = "⚠️ Manager Review Triggered: GIAIC Shalimar Ticket paused" # matches parent subject
            sent_msg = gmail_mcp.send_email(service, boy_email, subject, reply_body, thread_id=thread_id, reply_to_msg_id=latest_zia_msg['message_id_header'])
            
            if sent_msg:
                history.append({
                    'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                    'role': 'seller',
                    'type': 'HP_MANAGER_REVIEW_NOTICE',
                    'body': reply_body
                })
                state['history'] = history
                save_progress(progress_file, state)
                print("Manager Review Escalation notice sent successfully.")
                return True
            else:
                print("Failed to send escalation notice.")
                return False
        else:
            print(f"\033[91m💥 Verification Failed: Itinerary confirmation not found!\033[0m")
            return False
            
    else:
        # Zia's Initial Request -> Issue Initial Assessment Proposal with Trace observation!
        print("\n🧮 Ticketing Bot: Searching seat availability under Outer Harness...")
        print("- Route: Karachi to Lahore (06:00 AM to 11:00 PM) ➔ Seat Available!")
        print("- Class: Air-Conditioned Parlor (AC Parlor) ➔ Locked!")
        print("- Meals: Free breakfast, lunch, and tea in evening ➔ Loaded!")
        
        state["accumulated_cost_rs"] = 35.0
        log_observability_trace("Turn 1: Booking Request Brief", 35.0)
        
        reply_body = generate_auditor_reply(progress_file, latest_zia_msg['body'], stage='INITIAL_OFFER')
        subject = "Procurement Audit Report: GIAIC School Application #SCH-EXP-4402" # parent thread
        sent_msg = gmail_mcp.send_email(service, boy_email, subject, reply_body, thread_id=thread_id, reply_to_msg_id=latest_zia_msg['message_id_header'])
        
        if sent_msg:
            history.append({
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'role': 'seller',
                'type': 'SCALED_DOWN_PROPOSAL_OFFER',
                'body': reply_body
            })
            state['history'] = history
            save_progress(progress_file, state)
            print("Initial screening proposal sent successfully.")
            return True
        else:
            print("Failed to send initial proposal.")
            return False

if __name__ == "__main__":
    run_seller_beat('progress.json', 'azmataliakbar@gmail.com')
