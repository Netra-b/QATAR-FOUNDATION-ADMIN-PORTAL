from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from models import Opportunity, db

opp_bp = Blueprint('opportunities', __name__)

@opp_bp.route('/opportunities', methods=['GET'])
@login_required
def get_opportunities():
    opportunities = Opportunity.query.filter_by(user_id=current_user.id).all()
    return jsonify([opp.to_dict() for opp in opportunities]), 200

@opp_bp.route('/opportunities', methods=['POST'])
@login_required
def create_opportunity():
    data = request.get_json()
    if not data:
        return jsonify({'error': 'No input data provided'}), 400

    required_fields = ['name', 'duration', 'start_date', 'description', 'skills', 'category', 'future_opportunities']
    for field in required_fields:
        if field not in data or not str(data[field]).strip():
            return jsonify({'error': f'Missing required field: {field}'}), 400

    new_opp = Opportunity(
        user_id=current_user.id,
        name=data['name'],
        duration=data['duration'],
        start_date=data['start_date'],
        description=data['description'],
        skills=data['skills'],
        category=data['category'],
        future_opportunities=data['future_opportunities'],
        max_applicants=data.get('max_applicants')
    )

    db.session.add(new_opp)
    db.session.commit()

    return jsonify(new_opp.to_dict()), 201

@opp_bp.route('/opportunities/<int:id>', methods=['GET'])
@login_required
def get_opportunity(id):
    opp = db.session.get(Opportunity, id)
    if not opp:
        return jsonify({'error': 'Opportunity not found'}), 404
        
    if opp.user_id != current_user.id:
        return jsonify({'error': 'Unauthorized access'}), 403

    return jsonify(opp.to_dict()), 200

@opp_bp.route('/opportunities/<int:id>', methods=['PUT'])
@login_required
def edit_opportunity(id):
    opp = db.session.get(Opportunity, id)
    if not opp:
        return jsonify({'error': 'Opportunity not found'}), 404
        
    if opp.user_id != current_user.id:
        return jsonify({'error': 'Unauthorized access'}), 403

    data = request.get_json()
    if not data:
        return jsonify({'error': 'No input data provided'}), 400

    updatable_fields = ['name', 'duration', 'start_date', 'description', 'skills', 'category', 'future_opportunities', 'max_applicants']
    for field in updatable_fields:
        if field in data:
            setattr(opp, field, data[field])

    db.session.commit()
    return jsonify(opp.to_dict()), 200

@opp_bp.route('/opportunities/<int:id>', methods=['DELETE'])
@login_required
def delete_opportunity(id):
    opp = db.session.get(Opportunity, id)
    if not opp:
        return jsonify({'error': 'Opportunity not found'}), 404
        
    if opp.user_id != current_user.id:
        return jsonify({'error': 'Unauthorized access'}), 403

    db.session.delete(opp)
    db.session.commit()

    return jsonify({'message': 'Opportunity deleted successfully'}), 200
