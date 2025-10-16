const mongoose = require('mongoose');

const transactionSchema = new mongoose.Schema({
  module_id: {
    type: String,
    required: true
  },
  number_id: {
    type: String,
    required: true
  },
  amount: {
    type: Number,
    required: true
  },
  int_date: {
    type: Date,
    required: true,
    default: Date.now
  },
  category_id: {
    type: mongoose.Schema.Types.ObjectId,
    ref: 'Category',
    required: true
  },
  status: {
    type: String,
    enum: ['pending', 'completed', 'failed', 'cancelled'],
    default: 'pending'
  },
  transaction_details: {
    index: String,
    predatory: Boolean
  }
}, {
  timestamps: true
});

module.exports = mongoose.model('Transaction', transactionSchema);