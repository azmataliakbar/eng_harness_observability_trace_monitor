# -*- coding: utf-8 -*-
import os
import json
import time
import socket
from datetime import datetime
import google.generativeai as genai
import gmail_mcp

socket.setdefaulttimeout(60)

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

def run_buyer_beat(progress_file, recipient_email):
    print(f"\n\033[94m👦 --- [Zia Khan (Passenger) OODA Beat: {progress_file}] ---\033[0m")
    
    state = load_progress(progress_file)
    if not state:
        state = {
            "status": "INITIATED",
            "booking_id": "PKR-SHALIMAR-5503",
            "passenger_name": "Zia Khan",
            "train_name": "Shalimar Express",
            "travel_class": "Air-Conditioned Parlor (AC Parlor)",
            "route": "Karachi to Lahore",
            "timings": "06:00 AM to 11:00 PM",
            "ticket_price": "Rs: 15,000",
            "meals": "Free breakfast, lunch, and tea in evening",
            "extra_restaurant_service": False,
            "accumulated_cost_usd": 0.0,
            "boy_email": None,
            "girl_email": recipient_email,
            "thread_id": None,
            "start_time": time.time(),
            "history": []
        }
        
    status = state.get('status', 'INITIATED')
    girl_email = state.get('girl_email', recipient_email)
    thread_id = state.get('thread_id')
    start_time = state.get('start_time', 0)
    history = state.get('history', [])
    
    print(f"Passenger State: {status}")
    
    if status == 'APPROVED_CLOSED':
        print("Passenger: Pakistan Railway booking has been committed, signed, and closed! No further actions.")
        return True

    # Connect to Gmail with execute_with_retry wrapping profile requests
    try:
        service = gmail_mcp.get_gmail_service('token_zia.json')
        profile_req = service.users().getProfile(userId='me')
        my_email = gmail_mcp.execute_with_retry(profile_req).get('emailAddress')
        state['boy_email'] = my_email
    except Exception as e:
        print(f"Gmail connection failed for Zia: {e}")
        return False

    # 1. INITIATED -> Send Railway Booking Brief
    if status == 'INITIATED':
        print("Drafting GIAIC Pakistan Railway booking brief #PKR-SHALIMAR-5503...")
        
        draft_body = (
            f"Dear Shalimar Express Ticketing Team,\n\n"
            f"Please find GIAIC's Pakistan Railway booking request (ID: PKR-SHALIMAR-5503):\n"
            f"- Passenger Name: Zia Khan\n"
            f"- Train Name: Shalimar Express\n"
            f"- Travel Class: Air-Conditioned Parlor (AC Parlor)\n"
            f"- Route: Karachi to Lahore (06:00 AM to 11:00 PM)\n"
            f"- Meals Included: Free breakfast, lunch, and tea in evening\n"
            f"- Base Ticket Price: Rs: 15,000\n\n"
            f"Please verify seat availability and let us know GIAIC's active booking trace parameters.\n\n"
            f"Sincerely,\n"
            f"Zia Khan\n"
            f"Shalimar Express Passenger"
        )
        
        print("✉️ Emailing Booking Brief to Wahiba Kiran...")
        subject = "Pakistan Railway Shalimar Express Booking Brief (#PKR-SHALIMAR-5503)"
        sent_msg = gmail_mcp.send_email(service, girl_email, subject, draft_body)
        
        if sent_msg:
            state['thread_id'] = sent_msg['threadId']
            state['status'] = 'AWAITING_REPLY'
            state['start_time'] = time.time()
            
            history.append({
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'message_id': sent_msg['id'],
                'role': 'buyer',
                'type': 'CLINICAL_BRIEF_SUBMITTED',
                'body': draft_body
            })
            state['history'] = history
            save_progress(progress_file, state)
            print("Booking brief query Sent. State updated to AWAITING_REPLY.")
            return True
        else:
            print("Failed to send brief request.")
            return False

    # 2. AWAITING_REPLY -> Check & Symmetrical Negotiate or Sign Contract
    elif status == 'AWAITING_REPLY':
        print("Checking for Ticketing Bot's response...")
        
        messages = gmail_mcp.fetch_thread_messages(service, thread_id)
        if not messages:
            print("🔍 Thread empty. Searching dynamically for replies...")
            try:
                search_query = f"from:{girl_email}"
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
                
        reply = gmail_mcp.get_latest_reply(service, thread_id, my_email)
        if not reply:
            print("No new replies found on the thread yet. Zia remains in current state.")
            return True # Handled, waiting
            
        processed_ids = [h.get('message_id') for h in history if h.get('role') == 'seller']
        if reply['id'] in processed_ids:
            print("Zia: Latest reply already processed. Awaiting new turns.")
            return True
            
        try:
            full_reply_msg = service.users().messages().get(userId='me', id=reply['id']).execute()
            reply_time_sec = int(full_reply_msg.get('internalDate', 0)) / 1000
            if reply_time_sec < (start_time - 300):
                print("⏭️ Ignored latest reply because it is a historical email from a previous run.")
                return True
        except Exception as e:
            print(f"Temporal validation failed: {e}")
            
        print(f"\n[NEW RESPONSE DETECTED FROM TICKETING BOT]")
        print(f"Content: \"{reply['body'][:100]}...\"")
        
        # Record incoming message
        history.append({
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'message_id': reply['id'],
            'role': 'seller',
            'body': reply['body']
        })
        
        # ----------------------------------------------------
        # MULTI-STAGE CLIENT ROUTING
        # ----------------------------------------------------
        has_escalated = any(h.get('type') == 'HP_MANAGER_REVIEW_NOTICE' for h in history)
        has_final_approval = any(h.get('type') == 'FINAL_MANAGER_APPROVAL' for h in history)
        
        if has_final_approval:
            # Zia accepts final budget release contract and signs with "I_AGREE"!
            print("✍️ Signing Contract: Zia accepts terms and signs with token 'I_AGREE'...")
            
            signature_body = (
                f"Dear Shalimar Express Ticketing Team,\\n\\n"
                f"Thank you for the final Shalimar Express premium ticket and for GIAIC's secure budget checkpoint backup.\\n\\n"
                f"I_AGREE.\\n\\n"
                f"Best regards,\\n"
                f"Zia Khan\\n"
                f"Shalimar Express Passenger"
            )
            gmail_mcp.send_email(service, girl_email, f"Re: {reply['subject']}", signature_body, thread_id=thread_id, reply_to_msg_id=reply['message_id_header'])
            state['status'] = 'APPROVED_CLOSED'
            
            history.append({
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'role': 'buyer',
                'type': 'CONTRACT_SIGNED_I_AGREE',
                'body': signature_body
            })
            
        elif has_escalated:
            # Zia receives the Escalation notice. Zia replies holding/waiting.
            print("⏳ Acknowledging Escalation: Zia confirms holding for manager review...")
            
            holding_body = (
                f"Dear Shalimar Express Ticketing Team,\\n\\n"
                f"Thank you for the update. We acknowledge that our AC Parlor ticketing trace for Rs: 15,000 has been logged to 'observability_trace.json' and is escalated to GIAIC's Senior Station Master.\\n\\n"
                f"We are standing by and await manual budget closing directly.\\n\\n"
                f"Sincerely,\\n"
                f"Zia Khan\\n"
                f"Shalimar Express Passenger"
            )
            gmail_mcp.send_email(service, girl_email, f"Re: {reply['subject']}", holding_body, thread_id=thread_id, reply_to_msg_id=reply['message_id_header'])
            
            history.append({
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'role': 'buyer',
                'type': 'HOLDING_FOR_REVIEW',
                'body': holding_body
            })
            
        else:
            # We received the initial booking trace report. Zia counter-submits approvals!
            print("🔧 Zia confirms AC Parlor itinerary & requests extra restaurant service...")
            
            negotiation_body = (
                f"Dear Shalimar Express Ticketing Team,\\n\\n"
                f"Thank you for the initial booking trace report.\\n\\n"
                f"We hereby confirm our approvals:\\n"
                f"- To execute the premium seat booking, we provide our authorization: CONFIRM_ITINERARY\\n"
                f"- Please enable our extra restaurant menu service as requested.\\n\\n"
                f"Sincerely,\\n"
                f"Zia Khan\\n"
                f"Shalimar Express Passenger"
            )
            gmail_mcp.send_email(service, girl_email, f"Re: {reply['subject']}", negotiation_body, thread_id=thread_id, reply_to_msg_id=reply['message_id_header'])
            
            history.append({
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'role': 'buyer',
                'type': 'RATE_COUNTER_PROPOSAL',
                'body': negotiation_body
            })
            
        state['last_beat'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        state['history'] = history
        save_progress(progress_file, state)
        print(f"Zia Beat Complete. New State Status: {state['status']}.")
        return True

if __name__ == "__main__":
    run_buyer_beat('progress.json', 'wahibakiran123@gmail.com')
