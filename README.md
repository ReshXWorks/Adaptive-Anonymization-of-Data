# Adaptive Anonymization of Data
Adaptive Anonymization of Data is a Python-based web application developed using Flask that explores context-aware data privacy and anonymization. It processes uploaded CSV datasets and applies different privacy controls based on the selected context, such as Medical, Advertising, Research, and Financial.
The application uses data masking, pseudonymization, and age generalization techniques to reduce the exposure of sensitive information while retaining selected data attributes for further use. Processed datasets can be downloaded, and SQLite is used for local data storage.

## What I Learned?
- **Data Anonymization:** Explored techniques for masking sensitive information and reducing personally identifiable information (PII) in datasets.
- **Context-Aware Privacy:** Understood how data privacy requirements can change depending on the purpose for which the data is being processed.
- **Pseudonymization:** Implemented randomized identifiers to replace original names in selected datasets.
- **Data Generalization:** Used age-range grouping to reduce the precision of individual age values.
- **CSV Processing:** Used Pandas to read, manipulate, and export structured datasets.
- **Web Application Development:** Built a web interface using Flask to accept dataset uploads and provide downloadable processed files.
- **Database Integration:** Used SQLite to store processed records locally.
- **Privacy-Preserving Data Handling:** Explored how sensitive attributes can be masked while retaining selected information for different application contexts.

## How Does It Work?
### 1. Dataset Upload
The user uploads a CSV file through the Flask web interface.
The application checks the file extension and reads the uploaded dataset using Pandas.

### 2. Privacy Context Selection
The user selects one of four predefined privacy contexts:
- **Medical:** Designed for datasets containing medical-related information.
- **Advertising:** Designed for datasets involving customer information and interests.
- **Research:** Designed for research-related datasets.
- **Financial:** Designed for datasets containing financial information.
Each context has a predefined set of privacy settings that determines how individual columns are handled.

### 3. Adaptive Anonymization
The application processes the dataset according to the selected privacy context.
The implemented techniques include:
- **Column Masking:** Replaces columns that are not permitted by the selected privacy settings with `ANONYMIZED`.
- **Name Pseudonymization:** Replaces original names with randomly generated identifiers such as `user42`.
- **Age Generalization:** Groups ages into ranges instead of retaining exact age values.
- **Financial Data Masking:** Retains only the last four digits of account numbers while masking the remaining digits.
*Note*: Age generalization uses different ranges depending on the selected context:
- Medical and Research: Six-year age intervals.
- Advertising and Financial: Ten-year age intervals.

### 4. Database Storage
The processed dataset is inserted into a local SQLite database.
The database is initialized automatically when the application is executed directly.

### 5. Processed Dataset Download
After processing, the application generates a new CSV file containing the transformed dataset.
The user can download the processed file through the web interface.

## Anonymization Techniques Used
| Technique | Description |
|---|---|
| Data Masking | Replaces selected sensitive columns with `ANONYMIZED`. |
| Pseudonymization | Replaces names with randomly generated identifiers. |
| Age Generalization | Converts exact ages into broader age ranges. |
| Partial Masking | Hides account numbers while retaining their last four digits. |
| Contextual Privacy Controls | Applies different predefined rules depending on the selected context. |

## Python Modules Used
| Module | Purpose |
|---|---|
| `flask` | Handles HTTP requests, templates, file uploads, and downloads. |
| `pandas` | Reads and transforms CSV datasets. |
| `os` | Handles directories and file operations. |
| `sqlite3` | Manages the local SQLite database. |
| `werkzeug.utils` | Provides filename sanitization using `secure_filename()`. |
| `random` | Generates randomized pseudonyms. |

## Requirements
- Python 3.8 or later.
- Flask
- Pandas
- Werkzeug

## Demo
https://github.com/user-attachments/assets/aa9be82b-2d02-4740-8254-32d640e41895

## Limitations and Learning Notes
This project was developed as an introductory exploration of context-aware data anonymization and privacy controls. The current implementation uses predefined privacy rules and basic transformation techniques. It does not yet implement formal privacy guarantees such as k-anonymity or differential privacy.
Other limitations include randomized pseudonyms that are not guaranteed to be unique, a fixed SQLite database schema, limited CSV validation, and the absence of authentication and role-based access control

## Future Improvements
- Dynamic identification of sensitive columns.
- Configurable, context-specific anonymization policies.
- Improved pseudonymization using consistent identifiers.
- Authentication and role-based access control.
- Interactive privacy analytics dashboard.
- Secure file handling and improved database management.
