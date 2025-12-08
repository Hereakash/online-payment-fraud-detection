# Quick Start Guide

Get up and running with the Online Payment Fraud Detection System in 5 minutes!

## 🚀 Quick Installation

### Using pip (Recommended)

```bash
# Clone the repository
git clone https://github.com/Hereakash/online-payment-fraud-detection.git
cd online-payment-fraud-detection

# Install dependencies
pip install -r requirements.txt

# Run the application
streamlit run app.py
```

### Using Docker

```bash
# Clone the repository
git clone https://github.com/Hereakash/online-payment-fraud-detection.git
cd online-payment-fraud-detection

# Build and run with Docker Compose
docker-compose up -d

# Access the app at http://localhost:8501
```

## 📝 First Transaction Analysis

1. Open your browser to `http://localhost:8501`

2. Fill in the transaction form:
   - **Step**: 1
   - **Type**: TRANSFER
   - **Amount**: 1000.00
   - **Sender ID**: C123456789
   - **Receiver ID**: C987654321
   - **Sender Old Balance**: 5000.00
   - **Sender New Balance**: 4000.00
   - **Receiver Old Balance**: 2000.00
   - **Receiver New Balance**: 3000.00

3. Click "Analyze Transaction" to see the fraud prediction!

## 📊 Try Batch Processing

1. Click "Batch Prediction" expander

2. Upload the included `sample_data.csv` file

3. Review predictions and download results

## 🎯 Generate Sample Data

1. Expand "Generate Sample Data" section

2. Choose number of samples (e.g., 100)

3. Click "Generate" to create synthetic transactions

4. Download the CSV to test batch processing

## 🔧 Common Issues

### Port Already in Use

```bash
# Use a different port
streamlit run app.py --server.port 8502
```

### Model File Missing

Make sure `fraud_model.pkl` exists in the project directory. If you're training your own model, run the Jupyter notebook first.

### Dependencies Error

```bash
# Upgrade pip and reinstall
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

## 📚 Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Check [CONTRIBUTING.md](CONTRIBUTING.md) to contribute
- Explore the Jupyter notebook to understand the model
- Customize the app.py for your specific use case

## 💡 Tips

- Use the **confidence threshold slider** in the sidebar to adjust sensitivity
- Toggle the **location map** for geographic insights
- Check **Analytics** tab for historical patterns
- Export **prediction history** for further analysis

## 🆘 Need Help?

- 📖 [Full Documentation](README.md)
- 🐛 [Report Issues](https://github.com/Hereakash/online-payment-fraud-detection/issues)
- 💬 [GitHub Discussions](https://github.com/Hereakash/online-payment-fraud-detection/discussions)

---

Happy fraud detecting! 🎉
