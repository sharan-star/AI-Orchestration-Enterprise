/**
 * Authentication Middleware
 * Simple authentication for API endpoints
 * In production, implement proper JWT/OAuth authentication
 */

/**
 * Simple API key authentication middleware
 * In production, use proper JWT tokens or OAuth
 */
function authenticate(req, res, next) {
    // Get API key from header or query parameter
    const apiKey = req.headers['x-api-key'] || req.query.apiKey;
    
    // In production, validate against database
    const validApiKey = process.env.API_KEY || 'demo-api-key-12345';
    
    // For demo purposes, allow requests without API key
    // In production, remove this and enforce authentication
    if (!apiKey && process.env.NODE_ENV === 'production') {
        return res.status(401).json({
            success: false,
            error: {
                message: 'Unauthorized: API key required',
                status: 401
            }
        });
    }
    
    if (apiKey && apiKey !== validApiKey && process.env.NODE_ENV === 'production') {
        return res.status(401).json({
            success: false,
            error: {
                message: 'Unauthorized: Invalid API key',
                status: 401
            }
        });
    }
    
    // Attach user info to request (in production, decode from JWT)
    req.user = {
        id: 'demo-user',
        role: 'admin'
    };
    
    next();
}

/**
 * Role-based authorization middleware
 */
function authorize(...allowedRoles) {
    return (req, res, next) => {
        const userRole = req.user?.role || 'guest';
        
        if (!allowedRoles.includes(userRole)) {
            return res.status(403).json({
                success: false,
                error: {
                    message: 'Forbidden: Insufficient permissions',
                    status: 403
                }
            });
        }
        
        next();
    };
}

module.exports = {
    authenticate,
    authorize
};

