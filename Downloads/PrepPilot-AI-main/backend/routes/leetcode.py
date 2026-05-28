from flask import Blueprint, request, jsonify

from middleware.auth_middleware import token_required

from services.leetcode_service import (

    start_verification,

    verify_account,

    sync_profile,

    get_saved_profile,

    remove_account
)

# =========================================================
# BLUEPRINT
# =========================================================

leetcode = Blueprint(
    "leetcode",
    __name__
)

# =========================================================
# START VERIFICATION
# =========================================================

@leetcode.route(
    "/leetcode/start-verification",
    methods=["POST"]
)
@token_required
def start_leetcode_verification():

    user_email = request.user["email"]

    data = request.json

    username = data.get("username")

    result = start_verification(

        user_email,
        username
    )

    status = (
        200
        if result["success"]
        else 400
    )

    return jsonify(result), status

# =========================================================
# VERIFY ACCOUNT
# =========================================================

@leetcode.route(
    "/leetcode/verify",
    methods=["POST"]
)
@token_required
def verify_leetcode():

    user_email = request.user["email"]

    result = verify_account(
        user_email
    )

    status = (
        200
        if result["success"]
        else 400
    )

    return jsonify(result), status

# =========================================================
# SYNC PROFILE
# =========================================================

@leetcode.route(
    "/leetcode/sync",
    methods=["POST"]
)
@token_required
def sync_leetcode():

    user_email = request.user["email"]

    result = sync_profile(
        user_email
    )

    status = (
        200
        if result["success"]
        else 400
    )

    return jsonify(result), status

# =========================================================
# GET PROFILE
# =========================================================

@leetcode.route(
    "/leetcode/profile",
    methods=["GET"]
)
@token_required
def get_profile():

    user_email = request.user["email"]

    result = get_saved_profile(
        user_email
    )

    status = (
        200
        if result["success"]
        else 404
    )

    return jsonify(result), status

# =========================================================
# REMOVE ACCOUNT
# =========================================================

@leetcode.route(
    "/leetcode/remove",
    methods=["DELETE"]
)
@token_required
def remove_leetcode():

    user_email = request.user["email"]

    result = remove_account(
        user_email
    )

    return jsonify(result), 200

# =========================================================
# HEALTH CHECK
# =========================================================

@leetcode.route(
    "/leetcode/test",
    methods=["GET"]
)
def leetcode_test():

    return jsonify({

        "success": True,

        "message":
            "LeetCode routes working"

    }), 200