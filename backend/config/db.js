/**
 * Database Configuration
 * Handles MongoDB connection or JSON file fallback
 */

const fs = require('fs');
const path = require('path');

// Database configuration
const DB_CONFIG = {
    // MongoDB connection string (if using MongoDB)
    mongoUri: process.env.MONGODB_URI || 'mongodb://localhost:27017/ai_orchestration',
    
    // JSON file paths (fallback)
    logsPath: path.join(__dirname, '../../database/workflow_logs.json'),
    metadataPath: path.join(__dirname, '../../database/model_metadata.json')
};

/**
 * Initialize JSON database files if they don't exist
 */
function initializeJSONDatabase() {
    try {
        const dbDir = path.dirname(DB_CONFIG.logsPath);
        
        // Create database directory if it doesn't exist
        if (!fs.existsSync(dbDir)) {
            fs.mkdirSync(dbDir, { recursive: true });
        }
        
        // Initialize workflow_logs.json if it doesn't exist
        if (!fs.existsSync(DB_CONFIG.logsPath)) {
            fs.writeFileSync(DB_CONFIG.logsPath, JSON.stringify([], null, 2));
        }
        
        // Initialize model_metadata.json if it doesn't exist
        if (!fs.existsSync(DB_CONFIG.metadataPath)) {
            fs.writeFileSync(DB_CONFIG.metadataPath, JSON.stringify({}, null, 2));
        }
        
        console.log('✓ JSON database initialized');
    } catch (error) {
        console.error('Error initializing JSON database:', error);
    }
}

/**
 * Read JSON file
 */
function readJSONFile(filePath) {
    try {
        if (!fs.existsSync(filePath)) {
            return null;
        }
        const data = fs.readFileSync(filePath, 'utf8');
        return JSON.parse(data);
    } catch (error) {
        console.error(`Error reading JSON file ${filePath}:`, error);
        return null;
    }
}

/**
 * Write JSON file
 */
function writeJSONFile(filePath, data) {
    try {
        fs.writeFileSync(filePath, JSON.stringify(data, null, 2));
        return true;
    } catch (error) {
        console.error(`Error writing JSON file ${filePath}:`, error);
        return false;
    }
}

// Initialize on module load
initializeJSONDatabase();

module.exports = {
    DB_CONFIG,
    readJSONFile,
    writeJSONFile,
    initializeJSONDatabase
};

