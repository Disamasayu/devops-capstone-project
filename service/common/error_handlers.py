"""
Module: error_handlers
"""
from flask import jsonify
from service import app
from service.common import status


@app.errorhandler(status.HTTP_404_NOT_FOUND)
def not_found(error):
    """Handles 404 Not Found"""
    message = str(error)
    app.logger.warning(message)
    return jsonify(
        status=status.HTTP_404_NOT_FOUND,
        error="Not Found",
        message=message
    ), status.HTTP_404_NOT_FOUND


@app.errorhandler(status.HTTP_405_METHOD_NOT_ALLOWED)
def method_not_supported(error):
    """Handles 405 Method Not Supported"""
    message = str(error)
    app.logger.warning(message)
    return jsonify(
        status=status.HTTP_405_METHOD_NOT_ALLOWED,
        error="Method not Allowed",
        message=message
    ), status.HTTP_405_METHOD_NOT_ALLOWED


@app.errorhandler(status.HTTP_415_UNSUPPORTED_MEDIA_TYPE)
def mediatype_not_supported(error):
    """Handles 415 Media Not Supported"""
    message = str(error)
    app.logger.warning(message)
    return jsonify(
        status=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE,
        error="Unsupported media type",
        message=message
    ), status.HTTP_415_UNSUPPORTED_MEDIA_TYPE


@app.errorhandler(status.HTTP_500_INTERNAL_SERVER_ERROR)
def internal_server_error(error):
    """Handles 500 Internal Server Error"""
    message = str(error)
    app.logger.error(message)
    return jsonify(
        status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        error="Internal Server Error",
        message=message
    ), status.HTTP_500_INTERNAL_SERVER_ERROR