# 💳 Online Payment Fraud Detection System

A comprehensive machine learning-based fraud detection system for online payment transactions, featuring an interactive Streamlit web application with real-time prediction capabilities, batch processing, and detailed analytics.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/streamlit-1.0+-red.svg)
![scikit-learn](https://img.shields.io/badge/scikit--learn-latest-orange.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Demo](#demo)
- [Installation](#installation)
- [Usage](#usage)
- [Dataset](#dataset)
- [Model Details](#model-details)
- [Project Structure](#project-structure)
- [API Reference](#api-reference)
- [Contributing](#contributing)
- [Security](#security)
- [License](#license)
- [Acknowledgments](#acknowledgments)

> 🚀 **New to this project?** Check out the [Quick Start Guide](QUICKSTART.md) to get up and running in 5 minutes!

## 🎯 Overview

This project implements an AI-powered fraud detection system specifically designed for online payment transactions. The system uses machine learning algorithms to analyze transaction patterns and identify potentially fraudulent activities in real-time. Built with Python and deployed as an interactive Streamlit application, it provides both single transaction analysis and batch processing capabilities.

### Key Highlights

- **Real-time Detection**: Instant fraud analysis for individual transactions
- **Batch Processing**: Upload CSV files for bulk transaction analysis
- **Balance Validation**: Automatic detection of balance inconsistencies
- **Geographic Tracking**: Location-based transaction monitoring
- **Interactive Analytics**: Comprehensive visualization and reporting
- **High Accuracy**: Trained on real-world transaction data

## ✨ Features

### Core Functionality

- **Single Transaction Analysis**
  - Real-time fraud prediction with confidence scores
  - Automatic balance consistency checking
  - Support for multiple transaction types (CASH_OUT, PAYMENT, CASH_IN, TRANSFER, DEBIT)
  - Transaction categorization (Shopping, Bills, Transfer, Entertainment, Other)

- **Batch Processing**
  - CSV file upload for bulk predictions
  - Downloadable results with fraud indicators
  - Balance mismatch detection for all transactions
  - Error handling for malformed data

- **Advanced Analytics**
  - Transaction history tracking
  - Category-based analysis with interactive charts
  - Balance mismatch distribution analysis
  - Statistical insights and fraud rate metrics
  - Geographic location mapping

- **User Experience**
  - Clean, intuitive interface
  - Responsive design
  - Customizable confidence thresholds
  - Toggle-able location map display
  - Sample data generation for testing

## 🚀 Demo

### Main Interface
The application provides an easy-to-use interface for entering transaction details:
- Transaction metadata (step, type, amount)
- Sender information (ID, old/new balances)
- Receiver information (ID, old/new balances)
- System flags and categories

### Analytics Dashboard
- **History Tab**: View all past predictions with filtering options
- **Category Analysis**: Visual breakdown of transactions by category
- **Balance Mismatches**: Identify inconsistencies in balance calculations
- **Statistics**: Key metrics including fraud rate and mismatch rates

## 📦 Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager
- Git (for cloning the repository)

### Step-by-Step Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Hereakash/online-payment-fraud-detection.git
   cd online-payment-fraud-detection
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   # On Windows
   python -m venv venv
   venv\Scripts\activate

   # On macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install required packages**
   ```bash
   pip install -r requirements.txt
   ```

4. **Verify installation**
   ```bash
   # Quick verification
   python -c "import streamlit; import sklearn; import pandas; print('All packages installed successfully!')"
   
   # Or run the comprehensive validation script
   python validate_setup.py
   ```

### Docker Installation (Optional)

You can also run the application using Docker:

```bash
# Build the Docker image
docker build -t fraud-detection .

# Run the container
docker run -p 8501:8501 fraud-detection
```

## 🎮 Usage

### Running the Application

1. **Start the Streamlit app**
   ```bash
   streamlit run app.py
   ```

2. **Access the application**
   - Open your web browser
   - Navigate to `http://localhost:8501`

### Single Transaction Prediction

1. Enter transaction details in the form:
   - **Step**: Transaction sequence number
   - **Type**: Select from CASH_OUT, PAYMENT, CASH_IN, TRANSFER, or DEBIT
   - **Amount**: Transaction amount in USD
   - **Category**: Transaction category for analytics
   - **Sender ID**: Customer ID of the sender (format: C + 9 digits)
   - **Receiver ID**: Customer ID of the receiver
   - **Balances**: Old and new balances for both sender and receiver
   - **Is Flagged**: Check if the transaction was flagged by the system

2. Click "Analyze Transaction" to get instant results

3. Review the output:
   - Fraud prediction (Fraud/Legit) with confidence score
   - Balance consistency checks
   - Location information (if enabled)

### Batch Processing

1. Click on "Batch Prediction" expander
2. Prepare a CSV file with the following columns:
   ```
   Step, Type, Amount, Sender, Receiver, Sender Old Balance, 
   Sender New Balance, Receiver Old Balance, Receiver New Balance, Is Flagged
   ```

3. Upload your CSV file
4. Review predictions in the data table
5. Download results using the "Download Results" button

### Generating Sample Data

1. Navigate to the "Generate Sample Data" expander
2. Specify the number of samples (10-1000)
3. Click "Generate" to create synthetic transactions
4. Download the generated CSV for testing

## 📊 Dataset

The model was trained on the `onlinefrauds.csv` dataset, which contains:

- **Transaction Records**: Multiple transaction entries with various attributes
- **Features Used**:
  - `step`: Transaction timestamp (1 hour unit)
  - `type`: Transaction type (CASH_OUT, PAYMENT, CASH_IN, TRANSFER, DEBIT)
  - `amount`: Transaction amount
  - `nameOrig`: Customer ID (sender)
  - `oldbalanceOrg`: Initial sender balance
  - `newbalanceOrig`: New sender balance after transaction
  - `nameDest`: Customer ID (receiver)
  - `oldbalanceDest`: Initial receiver balance
  - `newbalanceDest`: New receiver balance after transaction
  - `isFraud`: Target variable (0 = legitimate, 1 = fraudulent)
  - `isFlaggedFraud`: System flag for suspicious transactions

### Data Characteristics

- **Imbalanced Dataset**: Fraud cases are typically <1% of total transactions
- **Real-world Patterns**: Based on actual payment transaction patterns
- **Multiple Transaction Types**: Covers various payment scenarios

## 🧠 Model Details

### Algorithm

The fraud detection model uses a **Decision Tree Classifier** from scikit-learn.

### Model Architecture

- **Algorithm**: Decision Tree Classifier
- **Training Features**: 
  - Transaction type (encoded)
  - Transaction amount
  - Sender's old balance
  - Sender's new balance
  - Receiver's old balance
  - Receiver's new balance
  - Sender and receiver IDs (encoded)
  - System flags

### Training Process

1. Data preprocessing and feature encoding
2. Train-test split (80-20 ratio)
3. Model training with Decision Tree Classifier
4. Model serialization using joblib

### Model Performance

The model is evaluated on:
- **Accuracy**: Overall prediction accuracy
- **Precision**: Correct fraud predictions
- **Recall**: Fraud detection rate
- **F1-Score**: Balanced performance metric

### Feature Engineering

- Transaction type mapping to numerical values
- Customer ID encoding using hash functions
- Balance consistency validation
- Temporal pattern analysis

## 📁 Project Structure

```
online-payment-fraud-detection/
│
├── app.py                              # Main Streamlit application
├── fraud_model.pkl                     # Trained ML model (serialized)
├── Online Payments Fraud Detection.ipynb  # Jupyter notebook for model training
├── requirements.txt                    # Python dependencies
├── requirements-dev.txt                # Development dependencies
│
├── README.md                          # Project documentation (this file)
├── QUICKSTART.md                      # Quick start guide
├── CONTRIBUTING.md                    # Contribution guidelines
├── CHANGELOG.md                       # Version history
├── SECURITY.md                        # Security policies
├── LICENSE                            # MIT License
│
├── Dockerfile                         # Docker container configuration
├── docker-compose.yml                 # Docker Compose configuration
├── .dockerignore                      # Docker ignore rules
├── .gitignore                         # Git ignore rules
├── .env.example                       # Environment variables template
│
├── setup.py                           # Package installation script
├── validate_setup.py                  # Setup validation script
├── sample_data.csv                    # Example CSV for testing
│
├── .github/                           # GitHub configuration
│   └── workflows/
│       └── ci.yml                     # CI/CD pipeline
│
├── prediction_history.csv             # Generated transaction history (after first run)
│
└── data/                              # Dataset directory (optional)
    └── onlinefrauds.csv              # Training dataset (not included)
```

## 🔧 API Reference

### Core Functions

#### `load_model()`
Loads the pre-trained fraud detection model from `fraud_model.pkl`.

**Returns**: Trained model object

#### `prepare_input_data(...)`
Prepares transaction data for model prediction.

**Parameters**:
- `step` (int): Transaction step number
- `tx_type` (str): Transaction type
- `amount` (float): Transaction amount
- `sender` (str): Sender ID
- `receiver` (str): Receiver ID
- `oldbalance_org` (float): Sender's initial balance
- `newbalance_orig` (float): Sender's new balance
- `oldbalance_dest` (float): Receiver's initial balance
- `newbalance_dest` (float): Receiver's new balance
- `is_flagged` (bool): System flag status

**Returns**: NumPy array ready for prediction

#### `make_prediction(model, input_data)`
Makes a fraud prediction with confidence score.

**Parameters**:
- `model`: Trained model object
- `input_data`: Prepared input array

**Returns**: Tuple (prediction, probability)

#### `check_balances(...)`
Validates balance consistency based on transaction type.

**Returns**: Tuple (sender_mismatch, receiver_mismatch, expected_sender, expected_receiver)

### Transaction Types

| Type | Code | Description |
|------|------|-------------|
| CASH_OUT | 1 | Cash withdrawal |
| PAYMENT | 2 | Payment transaction |
| CASH_IN | 3 | Cash deposit |
| TRANSFER | 4 | Money transfer |
| DEBIT | 5 | Debit transaction |

## 🤝 Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for details on:

- Code of Conduct
- Development setup
- How to submit changes
- Coding standards
- Testing requirements

### Quick Start for Contributors

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Make your changes
4. Run tests and ensure code quality
5. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
6. Push to the branch (`git push origin feature/AmazingFeature`)
7. Open a Pull Request

## 🔒 Security

Security is a top priority for a fraud detection system. Please see [SECURITY.md](SECURITY.md) for:

- Reporting security vulnerabilities
- Security best practices
- Deployment security guidelines
- Compliance considerations

**Important**: Never commit real transaction data or API keys to the repository.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Dataset**: Based on real-world online payment transaction data
- **Libraries**: Built with scikit-learn, Streamlit, Pandas, and other open-source tools
- **Community**: Thanks to all contributors and users who provide feedback

## 📞 Contact & Support

- **Issues**: Report bugs or request features via [GitHub Issues](https://github.com/Hereakash/online-payment-fraud-detection/issues)
- **Discussions**: Join the conversation in [GitHub Discussions](https://github.com/Hereakash/online-payment-fraud-detection/discussions)

## 🔮 Future Enhancements

- [ ] Integration with real-time payment APIs
- [ ] Advanced deep learning models (LSTM, Neural Networks)
- [ ] Multi-language support
- [ ] Mobile application
- [ ] RESTful API for external integration
- [ ] Enhanced visualization with more chart types
- [ ] User authentication and role-based access
- [ ] Email/SMS alerts for fraud detection
- [ ] Integration with popular payment gateways

## 📈 Version History

- **v1.0.0** (Current): Initial release with core functionality
  - Real-time fraud detection
  - Batch processing
  - Interactive analytics
  - Balance validation

---

**Made with ❤️ by [Hereakash](https://github.com/Hereakash)** and [Devax27](https://github.com/Devax27)**

*If you find this project helpful, please consider giving it a ⭐ on GitHub!*
