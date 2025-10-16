const { pool } = require('../config/database');

// GET /transactions - List all SMS transactions
const getAllTransactions = async (req, res) => {
  try {
    const [transactions] = await pool.execute(`
      SELECT t.*, c.category_name, c.description 
      FROM transactions t 
      LEFT JOIN categories c ON t.category_id = c.category_id 
      ORDER BY t.int_date DESC
    `);
    
    res.json({
      success: true,
      count: transactions.length,
      data: transactions
    });
  } catch (error) {
    console.error('Error fetching transactions:', error);
    res.status(500).json({
      success: false,
      message: 'Error fetching transactions',
      error: error.message
    });
  }
};

// GET /transactions/{id} - View one transaction
const getTransactionById = async (req, res) => {
  try {
    const [transactions] = await pool.execute(`
      SELECT t.*, c.category_name, c.description 
      FROM transactions t 
      LEFT JOIN categories c ON t.category_id = c.category_id 
      WHERE t.int_id = ?
    `, [req.params.id]);
    
    if (transactions.length === 0) {
      return res.status(404).json({
        success: false,
        message: 'Transaction not found'
      });
    }
    
    res.json({
      success: true,
      data: transactions[0]
    });
  } catch (error) {
    console.error('Error fetching transaction:', error);
    res.status(500).json({
      success: false,
      message: 'Error fetching transaction',
      error: error.message
    });
  }
};

// POST /transactions - Add a new transaction
const createTransaction = async (req, res) => {
  try {
    const {
      module_id,
      number_id,
      amount,
      int_date,
      category_id,
      status,
      transaction_index,
      predatory
    } = req.body;

    // Validate required fields
    if (!module_id || !number_id || !amount || !category_id) {
      return res.status(400).json({
        success: false,
        message: 'Missing required fields: module_id, number_id, amount, category_id'
      });
    }

    const [result] = await pool.execute(`
      INSERT INTO transactions 
      (module_id, number_id, amount, int_date, category_id, status, transaction_index, predatory) 
      VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    `, [
      module_id,
      number_id,
      amount,
      int_date || new Date(),
      category_id,
      status || 'pending',
      transaction_index || null,
      predatory || false
    ]);

    // Fetch the newly created transaction
    const [newTransaction] = await pool.execute(`
      SELECT t.*, c.category_name, c.description 
      FROM transactions t 
      LEFT JOIN categories c ON t.category_id = c.category_id 
      WHERE t.int_id = ?
    `, [result.insertId]);

    res.status(201).json({
      success: true,
      message: 'Transaction created successfully',
      data: newTransaction[0]
    });
  } catch (error) {
    console.error('Error creating transaction:', error);
    res.status(500).json({
      success: false,
      message: 'Error creating transaction',
      error: error.message
    });
  }
};

// PUT /transactions/{id} - Update an existing record
const updateTransaction = async (req, res) => {
  try {
    const {
      module_id,
      number_id,
      amount,
      int_date,
      category_id,
      status,
      transaction_index,
      predatory
    } = req.body;

    // Check if transaction exists
    const [existing] = await pool.execute(
      'SELECT * FROM transactions WHERE int_id = ?',
      [req.params.id]
    );

    if (existing.length === 0) {
      return res.status(404).json({
        success: false,
        message: 'Transaction not found'
      });
    }

    // Update transaction
    await pool.execute(`
      UPDATE transactions 
      SET module_id = ?, number_id = ?, amount = ?, int_date = ?, 
          category_id = ?, status = ?, transaction_index = ?, predatory = ?
      WHERE int_id = ?
    `, [
      module_id || existing[0].module_id,
      number_id || existing[0].number_id,
      amount || existing[0].amount,
      int_date || existing[0].int_date,
      category_id || existing[0].category_id,
      status || existing[0].status,
      transaction_index || existing[0].transaction_index,
      predatory !== undefined ? predatory : existing[0].predatory,
      req.params.id
    ]);

    // Fetch updated transaction
    const [updatedTransaction] = await pool.execute(`
      SELECT t.*, c.category_name, c.description 
      FROM transactions t 
      LEFT JOIN categories c ON t.category_id = c.category_id 
      WHERE t.int_id = ?
    `, [req.params.id]);

    res.json({
      success: true,
      message: 'Transaction updated successfully',
      data: updatedTransaction[0]
    });
  } catch (error) {
    console.error('Error updating transaction:', error);
    res.status(500).json({
      success: false,
      message: 'Error updating transaction',
      error: error.message
    });
  }
};

// DELETE /transactions/{id} - Delete a record
const deleteTransaction = async (req, res) => {
  try {
    // Check if transaction exists
    const [existing] = await pool.execute(
      'SELECT * FROM transactions WHERE int_id = ?',
      [req.params.id]
    );

    if (existing.length === 0) {
      return res.status(404).json({
        success: false,
        message: 'Transaction not found'
      });
    }

    // Delete transaction
    await pool.execute(
      'DELETE FROM transactions WHERE int_id = ?',
      [req.params.id]
    );

    res.json({
      success: true,
      message: 'Transaction deleted successfully',
      data: existing[0]
    });
  } catch (error) {
    console.error('Error deleting transaction:', error);
    res.status(500).json({
      success: false,
      message: 'Error deleting transaction',
      error: error.message
    });
  }
};

module.exports = {
  getAllTransactions,
  getTransactionById,
  createTransaction,
  updateTransaction,
  deleteTransaction
};