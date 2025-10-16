const express = require('express');
const cors = require('cors');
require('dotenv').config();

const { testConnection } = require('./config/database');
const transactionRoutes = require('./routes/transactions');

const app = express();
const PORT = process.env.PORT || 3000;

// Middleware
app.use(cors());
app.use(express.json());

// Test database connection on startup
testConnection();

// Routes
app.use('/api/transactions', transactionRoutes);

// Basic route
app.get('/', (req, res) => {
  res.json({ 
    message: 'SMS Transactions API with MySQL is running!',
    database: 'MySQL',
    endpoints: {
      'GET /api/transactions': 'Get all transactions',
      'GET /api/transactions/:id': 'Get single transaction',
      'POST /api/transactions': 'Create new transaction',
      'PUT /api/transactions/:id': 'Update transaction',
      'DELETE /api/transactions/:id': 'Delete transaction'
    }
  });
});

// Error handling middleware
app.use((err, req, res, next) => {
  console.error(err.stack);
  res.status(500).json({ message: 'Something went wrong!' });
});

app.listen(PORT, () => {
  console.log(`🚀 Server is running on port ${PORT}`);
  console.log(`📍 Local: http://localhost:${PORT}`);
  console.log(`🗄️  Database: MySQL`);
});