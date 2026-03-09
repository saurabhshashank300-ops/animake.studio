#!/usr/bin/env python3
"""
Animake Studios - Backend Server
Handles contact form submissions and stores them in JSON (NoSQL-like storage)
"""

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import json
import os
from datetime import datetime
from pathlib import Path

app = Flask(__name__, static_folder='.', static_url_path='')
CORS(app)  # Enable CORS for all routes

# JSON database file
DB_FILE = 'data/contact_submissions.json'
DATA_DIR = Path('data')

# Ensure data directory exists
DATA_DIR.mkdir(exist_ok=True)

def load_submissions():
    """Load all submissions from JSON file"""
    if os.path.exists(DB_FILE):
        try:
            with open(DB_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return []
    return []

def save_submissions(submissions):
    """Save submissions to JSON file"""
    with open(DB_FILE, 'w', encoding='utf-8') as f:
        json.dump(submissions, f, indent=2, ensure_ascii=False)

@app.route('/')
def index():
    """Serve index.html"""
    return send_from_directory('.', 'index.html')

@app.route('/api/submit-contact', methods=['POST', 'OPTIONS'])
def submit_contact():
    """Handle contact form submissions"""
    if request.method == 'OPTIONS':
        return jsonify({'status': 'ok'}), 200
    
    try:
        data = request.get_json()
        
        # Validate required fields
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        name = data.get('name', '').strip()
        email = data.get('email', '').strip()
        message = data.get('message', '').strip()
        
        if not name:
            return jsonify({'error': 'Name is required'}), 400
        if not email:
            return jsonify({'error': 'Email is required'}), 400
        if not message:
            return jsonify({'error': 'Message is required'}), 400
        
        # Create submission object
        submission = {
            'id': datetime.now().strftime('%Y%m%d%H%M%S%f'),
            'name': name,
            'email': email,
            'message': message,
            'timestamp': datetime.now().isoformat(),
            'read': False
        }
        
        # Load existing submissions
        submissions = load_submissions()
        
        # Add new submission
        submissions.append(submission)
        
        # Save to JSON file
        save_submissions(submissions)
        
        return jsonify({
            'status': 'success',
            'message': 'Your message has been received! We will get back to you soon.',
            'id': submission['id']
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/submissions', methods=['GET'])
def get_submissions():
    """Get all contact submissions (for admin)"""
    try:
        submissions = load_submissions()
        # Return in reverse order (newest first)
        return jsonify({
            'status': 'success',
            'count': len(submissions),
            'submissions': list(reversed(submissions))
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/submission/<submission_id>', methods=['GET'])
def get_submission(submission_id):
    """Get a specific submission"""
    try:
        submissions = load_submissions()
        submission = next((s for s in submissions if s['id'] == submission_id), None)
        if submission:
            return jsonify({'status': 'success', 'submission': submission}), 200
        return jsonify({'error': 'Submission not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/submission/<submission_id>/read', methods=['PUT'])
def mark_read(submission_id):
    """Mark a submission as read"""
    try:
        submissions = load_submissions()
        submission = next((s for s in submissions if s['id'] == submission_id), None)
        if submission:
            submission['read'] = True
            save_submissions(submissions)
            return jsonify({'status': 'success'}), 200
        return jsonify({'error': 'Submission not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/submission/<submission_id>', methods=['DELETE'])
def delete_submission(submission_id):
    """Delete a submission"""
    try:
        submissions = load_submissions()
        submissions = [s for s in submissions if s['id'] != submission_id]
        save_submissions(submissions)
        return jsonify({'status': 'success'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get statistics about submissions"""
    try:
        submissions = load_submissions()
        total = len(submissions)
        unread = len([s for s in submissions if not s.get('read', False)])
        return jsonify({
            'status': 'success',
            'total': total,
            'unread': unread,
            'read': total - unread
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("=" * 50)
    print("  Animake Studios - Backend Server")
    print("=" * 50)
    print(f"Database: {DB_FILE}")
    print(f"Server: http://localhost:3000")
    print("=" * 50)
    app.run(debug=True, host='0.0.0.0', port=3000)
