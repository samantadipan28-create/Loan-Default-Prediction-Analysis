{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "f32a3234",
   "metadata": {},
   "outputs": [],
   "source": [
    "import pandas as pd \n",
    "import sqlite3 as sql"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 2,
   "id": "c3a45907",
   "metadata": {},
   "outputs": [],
   "source": [
    "conn = sql.connect(\"loan.db\")\n",
    "df = pd.read_csv(r\"C:\\DATA ANALYTICS\\PROJECT 3 - Loan Default Prediction\\data\\raw\\Loan_Default.csv\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 3,
   "id": "79c0d288",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "<class 'pandas.DataFrame'>\n",
      "RangeIndex: 148670 entries, 0 to 148669\n",
      "Data columns (total 34 columns):\n",
      " #   Column                     Non-Null Count   Dtype  \n",
      "---  ------                     --------------   -----  \n",
      " 0   ID                         148670 non-null  int64  \n",
      " 1   year                       148670 non-null  int64  \n",
      " 2   loan_limit                 145326 non-null  str    \n",
      " 3   Gender                     148670 non-null  str    \n",
      " 4   approv_in_adv              147762 non-null  str    \n",
      " 5   loan_type                  148670 non-null  str    \n",
      " 6   loan_purpose               148536 non-null  str    \n",
      " 7   Credit_Worthiness          148670 non-null  str    \n",
      " 8   open_credit                148670 non-null  str    \n",
      " 9   business_or_commercial     148670 non-null  str    \n",
      " 10  loan_amount                148670 non-null  int64  \n",
      " 11  rate_of_interest           112231 non-null  float64\n",
      " 12  Interest_rate_spread       112031 non-null  float64\n",
      " 13  Upfront_charges            109028 non-null  float64\n",
      " 14  term                       148629 non-null  float64\n",
      " 15  Neg_ammortization          148549 non-null  str    \n",
      " 16  interest_only              148670 non-null  str    \n",
      " 17  lump_sum_payment           148670 non-null  str    \n",
      " 18  property_value             133572 non-null  float64\n",
      " 19  construction_type          148670 non-null  str    \n",
      " 20  occupancy_type             148670 non-null  str    \n",
      " 21  Secured_by                 148670 non-null  str    \n",
      " 22  total_units                148670 non-null  str    \n",
      " 23  income                     139520 non-null  float64\n",
      " 24  credit_type                148670 non-null  str    \n",
      " 25  Credit_Score               148670 non-null  int64  \n",
      " 26  co-applicant_credit_type   148670 non-null  str    \n",
      " 27  age                        148470 non-null  str    \n",
      " 28  submission_of_application  148470 non-null  str    \n",
      " 29  LTV                        133572 non-null  float64\n",
      " 30  Region                     148670 non-null  str    \n",
      " 31  Security_Type              148670 non-null  str    \n",
      " 32  Status                     148670 non-null  int64  \n",
      " 33  dtir1                      124549 non-null  float64\n",
      "dtypes: float64(8), int64(5), str(21)\n",
      "memory usage: 38.6 MB\n"
     ]
    },
    {
     "data": {
      "text/plain": [
       "<bound method NDFrame.describe of             ID  year loan_limit             Gender approv_in_adv loan_type  \\\n",
       "0        24890  2019         cf  Sex Not Available         nopre     type1   \n",
       "1        24891  2019         cf               Male         nopre     type2   \n",
       "2        24892  2019         cf               Male           pre     type1   \n",
       "3        24893  2019         cf               Male         nopre     type1   \n",
       "4        24894  2019         cf              Joint           pre     type1   \n",
       "...        ...   ...        ...                ...           ...       ...   \n",
       "148665  173555  2019         cf  Sex Not Available         nopre     type1   \n",
       "148666  173556  2019         cf               Male         nopre     type1   \n",
       "148667  173557  2019         cf               Male         nopre     type1   \n",
       "148668  173558  2019         cf             Female         nopre     type1   \n",
       "148669  173559  2019         cf             Female         nopre     type1   \n",
       "\n",
       "       loan_purpose Credit_Worthiness open_credit business_or_commercial  ...  \\\n",
       "0                p1                l1        nopc                  nob/c  ...   \n",
       "1                p1                l1        nopc                    b/c  ...   \n",
       "2                p1                l1        nopc                  nob/c  ...   \n",
       "3                p4                l1        nopc                  nob/c  ...   \n",
       "4                p1                l1        nopc                  nob/c  ...   \n",
       "...             ...               ...         ...                    ...  ...   \n",
       "148665           p3                l1        nopc                  nob/c  ...   \n",
       "148666           p1                l1        nopc                  nob/c  ...   \n",
       "148667           p4                l1        nopc                  nob/c  ...   \n",
       "148668           p4                l1        nopc                  nob/c  ...   \n",
       "148669           p3                l1        nopc                  nob/c  ...   \n",
       "\n",
       "        credit_type  Credit_Score  co-applicant_credit_type    age  \\\n",
       "0               EXP           758                       CIB  25-34   \n",
       "1              EQUI           552                       EXP  55-64   \n",
       "2               EXP           834                       CIB  35-44   \n",
       "3               EXP           587                       CIB  45-54   \n",
       "4              CRIF           602                       EXP  25-34   \n",
       "...             ...           ...                       ...    ...   \n",
       "148665          CIB           659                       EXP  55-64   \n",
       "148666          CIB           569                       CIB  25-34   \n",
       "148667          CIB           702                       EXP  45-54   \n",
       "148668          EXP           737                       EXP  55-64   \n",
       "148669          CIB           830                       CIB  45-54   \n",
       "\n",
       "        submission_of_application        LTV Region Security_Type  Status  \\\n",
       "0                         to_inst  98.728814  south        direct       1   \n",
       "1                         to_inst        NaN  North        direct       1   \n",
       "2                         to_inst  80.019685  south        direct       0   \n",
       "3                        not_inst  69.376900  North        direct       0   \n",
       "4                        not_inst  91.886544  North        direct       0   \n",
       "...                           ...        ...    ...           ...     ...   \n",
       "148665                    to_inst  71.792763  south        direct       0   \n",
       "148666                   not_inst  74.428934  south        direct       0   \n",
       "148667                   not_inst  61.332418  North        direct       0   \n",
       "148668                    to_inst  70.683453  North        direct       0   \n",
       "148669                   not_inst  72.849462  North        direct       0   \n",
       "\n",
       "       dtir1  \n",
       "0       45.0  \n",
       "1        NaN  \n",
       "2       46.0  \n",
       "3       42.0  \n",
       "4       39.0  \n",
       "...      ...  \n",
       "148665  48.0  \n",
       "148666  15.0  \n",
       "148667  49.0  \n",
       "148668  29.0  \n",
       "148669  44.0  \n",
       "\n",
       "[148670 rows x 34 columns]>"
      ]
     },
     "execution_count": 3,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df.head()\n",
    "df.info()\n",
    "df.describe"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 4,
   "id": "aadf0e57",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "application/vnd.microsoft.datawrangler.viewer.v0+json": {
       "columns": [
        {
         "name": "index",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "0",
         "rawType": "int64",
         "type": "integer"
        }
       ],
       "ref": "56fba494-07da-49df-9539-dde94ccdf2dd",
       "rows": [
        [
         "ID",
         "0"
        ],
        [
         "year",
         "0"
        ],
        [
         "loan_limit",
         "3344"
        ],
        [
         "Gender",
         "0"
        ],
        [
         "approv_in_adv",
         "908"
        ],
        [
         "loan_type",
         "0"
        ],
        [
         "loan_purpose",
         "134"
        ],
        [
         "Credit_Worthiness",
         "0"
        ],
        [
         "open_credit",
         "0"
        ],
        [
         "business_or_commercial",
         "0"
        ],
        [
         "loan_amount",
         "0"
        ],
        [
         "rate_of_interest",
         "36439"
        ],
        [
         "Interest_rate_spread",
         "36639"
        ],
        [
         "Upfront_charges",
         "39642"
        ],
        [
         "term",
         "41"
        ],
        [
         "Neg_ammortization",
         "121"
        ],
        [
         "interest_only",
         "0"
        ],
        [
         "lump_sum_payment",
         "0"
        ],
        [
         "property_value",
         "15098"
        ],
        [
         "construction_type",
         "0"
        ],
        [
         "occupancy_type",
         "0"
        ],
        [
         "Secured_by",
         "0"
        ],
        [
         "total_units",
         "0"
        ],
        [
         "income",
         "9150"
        ],
        [
         "credit_type",
         "0"
        ],
        [
         "Credit_Score",
         "0"
        ],
        [
         "co-applicant_credit_type",
         "0"
        ],
        [
         "age",
         "200"
        ],
        [
         "submission_of_application",
         "200"
        ],
        [
         "LTV",
         "15098"
        ],
        [
         "Region",
         "0"
        ],
        [
         "Security_Type",
         "0"
        ],
        [
         "Status",
         "0"
        ],
        [
         "dtir1",
         "24121"
        ]
       ],
       "shape": {
        "columns": 1,
        "rows": 34
       }
      },
      "text/plain": [
       "ID                               0\n",
       "year                             0\n",
       "loan_limit                    3344\n",
       "Gender                           0\n",
       "approv_in_adv                  908\n",
       "loan_type                        0\n",
       "loan_purpose                   134\n",
       "Credit_Worthiness                0\n",
       "open_credit                      0\n",
       "business_or_commercial           0\n",
       "loan_amount                      0\n",
       "rate_of_interest             36439\n",
       "Interest_rate_spread         36639\n",
       "Upfront_charges              39642\n",
       "term                            41\n",
       "Neg_ammortization              121\n",
       "interest_only                    0\n",
       "lump_sum_payment                 0\n",
       "property_value               15098\n",
       "construction_type                0\n",
       "occupancy_type                   0\n",
       "Secured_by                       0\n",
       "total_units                      0\n",
       "income                        9150\n",
       "credit_type                      0\n",
       "Credit_Score                     0\n",
       "co-applicant_credit_type         0\n",
       "age                            200\n",
       "submission_of_application      200\n",
       "LTV                          15098\n",
       "Region                           0\n",
       "Security_Type                    0\n",
       "Status                           0\n",
       "dtir1                        24121\n",
       "dtype: int64"
      ]
     },
     "execution_count": 4,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df.isnull().sum()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 5,
   "id": "9be08b51",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "application/vnd.microsoft.datawrangler.viewer.v0+json": {
       "columns": [
        {
         "name": "index",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "0",
         "rawType": "int64",
         "type": "integer"
        }
       ],
       "ref": "5c28fcfa-e71f-45f2-b008-720d766d8c01",
       "rows": [
        [
         "ID",
         "0"
        ],
        [
         "year",
         "0"
        ],
        [
         "loan_limit",
         "3344"
        ],
        [
         "Gender",
         "0"
        ],
        [
         "approv_in_adv",
         "908"
        ],
        [
         "loan_type",
         "0"
        ],
        [
         "loan_purpose",
         "134"
        ],
        [
         "Credit_Worthiness",
         "0"
        ],
        [
         "open_credit",
         "0"
        ],
        [
         "business_or_commercial",
         "0"
        ],
        [
         "loan_amount",
         "0"
        ],
        [
         "rate_of_interest",
         "0"
        ],
        [
         "Interest_rate_spread",
         "0"
        ],
        [
         "Upfront_charges",
         "0"
        ],
        [
         "term",
         "0"
        ],
        [
         "Neg_ammortization",
         "121"
        ],
        [
         "interest_only",
         "0"
        ],
        [
         "lump_sum_payment",
         "0"
        ],
        [
         "property_value",
         "0"
        ],
        [
         "construction_type",
         "0"
        ],
        [
         "occupancy_type",
         "0"
        ],
        [
         "Secured_by",
         "0"
        ],
        [
         "total_units",
         "0"
        ],
        [
         "income",
         "0"
        ],
        [
         "credit_type",
         "0"
        ],
        [
         "Credit_Score",
         "0"
        ],
        [
         "co-applicant_credit_type",
         "0"
        ],
        [
         "age",
         "200"
        ],
        [
         "submission_of_application",
         "200"
        ],
        [
         "LTV",
         "0"
        ],
        [
         "Region",
         "0"
        ],
        [
         "Security_Type",
         "0"
        ],
        [
         "Status",
         "0"
        ],
        [
         "dtir1",
         "0"
        ]
       ],
       "shape": {
        "columns": 1,
        "rows": 34
       }
      },
      "text/plain": [
       "ID                              0\n",
       "year                            0\n",
       "loan_limit                   3344\n",
       "Gender                          0\n",
       "approv_in_adv                 908\n",
       "loan_type                       0\n",
       "loan_purpose                  134\n",
       "Credit_Worthiness               0\n",
       "open_credit                     0\n",
       "business_or_commercial          0\n",
       "loan_amount                     0\n",
       "rate_of_interest                0\n",
       "Interest_rate_spread            0\n",
       "Upfront_charges                 0\n",
       "term                            0\n",
       "Neg_ammortization             121\n",
       "interest_only                   0\n",
       "lump_sum_payment                0\n",
       "property_value                  0\n",
       "construction_type               0\n",
       "occupancy_type                  0\n",
       "Secured_by                      0\n",
       "total_units                     0\n",
       "income                          0\n",
       "credit_type                     0\n",
       "Credit_Score                    0\n",
       "co-applicant_credit_type        0\n",
       "age                           200\n",
       "submission_of_application     200\n",
       "LTV                             0\n",
       "Region                          0\n",
       "Security_Type                   0\n",
       "Status                          0\n",
       "dtir1                           0\n",
       "dtype: int64"
      ]
     },
     "execution_count": 5,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df[\"rate_of_interest\"] = df[\"rate_of_interest\"].fillna(df[\"rate_of_interest\"].median())\n",
    "df[\"Interest_rate_spread\"] = df[\"Interest_rate_spread\"].fillna(df[\"Interest_rate_spread\"].median())\n",
    "df[\"Upfront_charges\"] = df[\"Upfront_charges\"].fillna(df[\"Upfront_charges\"].median())\n",
    "df[\"term\"] = df[\"term\"].fillna(df[\"term\"].median())\n",
    "df[\"property_value\"] = df[\"property_value\"].fillna(df[\"property_value\"].median())\n",
    "df[\"income\"] = df[\"income\"].fillna(df[\"income\"].median())\n",
    "df[\"LTV\"] = df[\"LTV\"].fillna(df[\"LTV\"].median())\n",
    "df[\"dtir1\"] = df[\"dtir1\"].fillna(df[\"dtir1\"].median())\n",
    "df.isnull().sum()\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 6,
   "id": "1504238c",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "application/vnd.microsoft.datawrangler.viewer.v0+json": {
       "columns": [
        {
         "name": "index",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "0",
         "rawType": "int64",
         "type": "integer"
        }
       ],
       "ref": "f100038d-396d-4a8d-984a-93cb50273860",
       "rows": [
        [
         "ID",
         "0"
        ],
        [
         "year",
         "0"
        ],
        [
         "loan_limit",
         "0"
        ],
        [
         "Gender",
         "0"
        ],
        [
         "approv_in_adv",
         "0"
        ],
        [
         "loan_type",
         "0"
        ],
        [
         "loan_purpose",
         "0"
        ],
        [
         "Credit_Worthiness",
         "0"
        ],
        [
         "open_credit",
         "0"
        ],
        [
         "business_or_commercial",
         "0"
        ],
        [
         "loan_amount",
         "0"
        ],
        [
         "rate_of_interest",
         "0"
        ],
        [
         "Interest_rate_spread",
         "0"
        ],
        [
         "Upfront_charges",
         "0"
        ],
        [
         "term",
         "0"
        ],
        [
         "Neg_ammortization",
         "0"
        ],
        [
         "interest_only",
         "0"
        ],
        [
         "lump_sum_payment",
         "0"
        ],
        [
         "property_value",
         "0"
        ],
        [
         "construction_type",
         "0"
        ],
        [
         "occupancy_type",
         "0"
        ],
        [
         "Secured_by",
         "0"
        ],
        [
         "total_units",
         "0"
        ],
        [
         "income",
         "0"
        ],
        [
         "credit_type",
         "0"
        ],
        [
         "Credit_Score",
         "0"
        ],
        [
         "co-applicant_credit_type",
         "0"
        ],
        [
         "age",
         "0"
        ],
        [
         "submission_of_application",
         "0"
        ],
        [
         "LTV",
         "0"
        ],
        [
         "Region",
         "0"
        ],
        [
         "Security_Type",
         "0"
        ],
        [
         "Status",
         "0"
        ],
        [
         "dtir1",
         "0"
        ]
       ],
       "shape": {
        "columns": 1,
        "rows": 34
       }
      },
      "text/plain": [
       "ID                           0\n",
       "year                         0\n",
       "loan_limit                   0\n",
       "Gender                       0\n",
       "approv_in_adv                0\n",
       "loan_type                    0\n",
       "loan_purpose                 0\n",
       "Credit_Worthiness            0\n",
       "open_credit                  0\n",
       "business_or_commercial       0\n",
       "loan_amount                  0\n",
       "rate_of_interest             0\n",
       "Interest_rate_spread         0\n",
       "Upfront_charges              0\n",
       "term                         0\n",
       "Neg_ammortization            0\n",
       "interest_only                0\n",
       "lump_sum_payment             0\n",
       "property_value               0\n",
       "construction_type            0\n",
       "occupancy_type               0\n",
       "Secured_by                   0\n",
       "total_units                  0\n",
       "income                       0\n",
       "credit_type                  0\n",
       "Credit_Score                 0\n",
       "co-applicant_credit_type     0\n",
       "age                          0\n",
       "submission_of_application    0\n",
       "LTV                          0\n",
       "Region                       0\n",
       "Security_Type                0\n",
       "Status                       0\n",
       "dtir1                        0\n",
       "dtype: int64"
      ]
     },
     "execution_count": 6,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df[\"loan_limit\"] = df[\"loan_limit\"].fillna(df[\"loan_limit\"].mode()[0])\n",
    "df[\"approv_in_adv\"] = df[\"approv_in_adv\"].fillna(df[\"approv_in_adv\"].mode()[0])\n",
    "df[\"loan_purpose\"] = df[\"loan_purpose\"].fillna(df[\"loan_purpose\"].mode()[0])\n",
    "df[\"Neg_ammortization\"] = df[\"Neg_ammortization\"].fillna(df[\"Neg_ammortization\"].mode()[0])\n",
    "df[\"age\"] = df[\"age\"].fillna(df[\"age\"].mode()[0])\n",
    "df[\"submission_of_application\"] = df[\"submission_of_application\"].fillna(df[\"submission_of_application\"].mode()[0])\n",
    "df.isnull().sum()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 7,
   "id": "3a1f20d5",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "application/vnd.microsoft.datawrangler.viewer.v0+json": {
       "columns": [
        {
         "name": "index",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "ID",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "year",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "loan_amount",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "rate_of_interest",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "Interest_rate_spread",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "Upfront_charges",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "term",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "property_value",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "income",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "Credit_Score",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "LTV",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "Status",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "dtir1",
         "rawType": "float64",
         "type": "float"
        }
       ],
       "ref": "6018c2ba-9188-4651-908f-f81d88da4c6f",
       "rows": [
        [
         "count",
         "148637.0",
         "148637.0",
         "148637.0",
         "148637.0",
         "148637.0",
         "148637.0",
         "148637.0",
         "148637.0",
         "148637.0",
         "148637.0",
         "148637.0",
         "148637.0",
         "148637.0"
        ],
        [
         "mean",
         "99223.07654217994",
         "2019.0",
         "331149.8516520113",
         "4.031900267093658",
         "0.4290131743778467",
         "3057.6050676480286",
         "335.1419565787792",
         "489874.4323418799",
         "6884.129389048488",
         "699.7891103830136",
         "72.7714924821453",
         "0.24631821148166338",
         "37.93825225213103"
        ],
        [
         "std",
         "42917.297177329645",
         "0.0",
         "183903.17190049504",
         "0.4883939537139294",
         "0.44594300276093835",
         "2798.2092206893562",
         "58.40370898453653",
         "342000.22190477327",
         "6300.512384383062",
         "115.88024527857391",
         "17.904971975991327",
         "0.4308674960688758",
         "9.663210778900366"
        ],
        [
         "min",
         "24890.0",
         "2019.0",
         "16500.0",
         "0.0",
         "-3.638",
         "0.0",
         "96.0",
         "18000.0",
         "0.0",
         "500.0",
         "0.967478198",
         "0.0",
         "5.0"
        ],
        [
         "25%",
         "62056.0",
         "2019.0",
         "196500.0",
         "3.75",
         "0.1814",
         "1250.0",
         "360.0",
         "288000.0",
         "3840.0",
         "599.0",
         "63.29787234",
         "0.0",
         "33.0"
        ],
        [
         "50%",
         "99223.0",
         "2019.0",
         "296500.0",
         "3.99",
         "0.3904",
         "2596.45",
         "360.0",
         "418000.0",
         "5760.0",
         "699.0",
         "75.13586957",
         "0.0",
         "39.0"
        ],
        [
         "75%",
         "136391.0",
         "2019.0",
         "436500.0",
         "4.25",
         "0.6201",
         "3890.0",
         "360.0",
         "598000.0",
         "8280.0",
         "800.0",
         "84.72222222",
         "0.0",
         "44.0"
        ],
        [
         "max",
         "173559.0",
         "2019.0",
         "3576500.0",
         "8.0",
         "3.357",
         "60000.0",
         "360.0",
         "16508000.0",
         "578580.0",
         "900.0",
         "149.6376812",
         "1.0",
         "61.0"
        ]
       ],
       "shape": {
        "columns": 13,
        "rows": 8
       }
      },
      "text/html": [
       "<div>\n",
       "<style scoped>\n",
       "    .dataframe tbody tr th:only-of-type {\n",
       "        vertical-align: middle;\n",
       "    }\n",
       "\n",
       "    .dataframe tbody tr th {\n",
       "        vertical-align: top;\n",
       "    }\n",
       "\n",
       "    .dataframe thead th {\n",
       "        text-align: right;\n",
       "    }\n",
       "</style>\n",
       "<table border=\"1\" class=\"dataframe\">\n",
       "  <thead>\n",
       "    <tr style=\"text-align: right;\">\n",
       "      <th></th>\n",
       "      <th>ID</th>\n",
       "      <th>year</th>\n",
       "      <th>loan_amount</th>\n",
       "      <th>rate_of_interest</th>\n",
       "      <th>Interest_rate_spread</th>\n",
       "      <th>Upfront_charges</th>\n",
       "      <th>term</th>\n",
       "      <th>property_value</th>\n",
       "      <th>income</th>\n",
       "      <th>Credit_Score</th>\n",
       "      <th>LTV</th>\n",
       "      <th>Status</th>\n",
       "      <th>dtir1</th>\n",
       "    </tr>\n",
       "  </thead>\n",
       "  <tbody>\n",
       "    <tr>\n",
       "      <th>count</th>\n",
       "      <td>148637.000000</td>\n",
       "      <td>148637.0</td>\n",
       "      <td>1.486370e+05</td>\n",
       "      <td>148637.000000</td>\n",
       "      <td>148637.000000</td>\n",
       "      <td>148637.000000</td>\n",
       "      <td>148637.000000</td>\n",
       "      <td>1.486370e+05</td>\n",
       "      <td>148637.000000</td>\n",
       "      <td>148637.000000</td>\n",
       "      <td>148637.000000</td>\n",
       "      <td>148637.000000</td>\n",
       "      <td>148637.000000</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>mean</th>\n",
       "      <td>99223.076542</td>\n",
       "      <td>2019.0</td>\n",
       "      <td>3.311499e+05</td>\n",
       "      <td>4.031900</td>\n",
       "      <td>0.429013</td>\n",
       "      <td>3057.605068</td>\n",
       "      <td>335.141957</td>\n",
       "      <td>4.898744e+05</td>\n",
       "      <td>6884.129389</td>\n",
       "      <td>699.789110</td>\n",
       "      <td>72.771492</td>\n",
       "      <td>0.246318</td>\n",
       "      <td>37.938252</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>std</th>\n",
       "      <td>42917.297177</td>\n",
       "      <td>0.0</td>\n",
       "      <td>1.839032e+05</td>\n",
       "      <td>0.488394</td>\n",
       "      <td>0.445943</td>\n",
       "      <td>2798.209221</td>\n",
       "      <td>58.403709</td>\n",
       "      <td>3.420002e+05</td>\n",
       "      <td>6300.512384</td>\n",
       "      <td>115.880245</td>\n",
       "      <td>17.904972</td>\n",
       "      <td>0.430867</td>\n",
       "      <td>9.663211</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>min</th>\n",
       "      <td>24890.000000</td>\n",
       "      <td>2019.0</td>\n",
       "      <td>1.650000e+04</td>\n",
       "      <td>0.000000</td>\n",
       "      <td>-3.638000</td>\n",
       "      <td>0.000000</td>\n",
       "      <td>96.000000</td>\n",
       "      <td>1.800000e+04</td>\n",
       "      <td>0.000000</td>\n",
       "      <td>500.000000</td>\n",
       "      <td>0.967478</td>\n",
       "      <td>0.000000</td>\n",
       "      <td>5.000000</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>25%</th>\n",
       "      <td>62056.000000</td>\n",
       "      <td>2019.0</td>\n",
       "      <td>1.965000e+05</td>\n",
       "      <td>3.750000</td>\n",
       "      <td>0.181400</td>\n",
       "      <td>1250.000000</td>\n",
       "      <td>360.000000</td>\n",
       "      <td>2.880000e+05</td>\n",
       "      <td>3840.000000</td>\n",
       "      <td>599.000000</td>\n",
       "      <td>63.297872</td>\n",
       "      <td>0.000000</td>\n",
       "      <td>33.000000</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>50%</th>\n",
       "      <td>99223.000000</td>\n",
       "      <td>2019.0</td>\n",
       "      <td>2.965000e+05</td>\n",
       "      <td>3.990000</td>\n",
       "      <td>0.390400</td>\n",
       "      <td>2596.450000</td>\n",
       "      <td>360.000000</td>\n",
       "      <td>4.180000e+05</td>\n",
       "      <td>5760.000000</td>\n",
       "      <td>699.000000</td>\n",
       "      <td>75.135870</td>\n",
       "      <td>0.000000</td>\n",
       "      <td>39.000000</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>75%</th>\n",
       "      <td>136391.000000</td>\n",
       "      <td>2019.0</td>\n",
       "      <td>4.365000e+05</td>\n",
       "      <td>4.250000</td>\n",
       "      <td>0.620100</td>\n",
       "      <td>3890.000000</td>\n",
       "      <td>360.000000</td>\n",
       "      <td>5.980000e+05</td>\n",
       "      <td>8280.000000</td>\n",
       "      <td>800.000000</td>\n",
       "      <td>84.722222</td>\n",
       "      <td>0.000000</td>\n",
       "      <td>44.000000</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>max</th>\n",
       "      <td>173559.000000</td>\n",
       "      <td>2019.0</td>\n",
       "      <td>3.576500e+06</td>\n",
       "      <td>8.000000</td>\n",
       "      <td>3.357000</td>\n",
       "      <td>60000.000000</td>\n",
       "      <td>360.000000</td>\n",
       "      <td>1.650800e+07</td>\n",
       "      <td>578580.000000</td>\n",
       "      <td>900.000000</td>\n",
       "      <td>149.637681</td>\n",
       "      <td>1.000000</td>\n",
       "      <td>61.000000</td>\n",
       "    </tr>\n",
       "  </tbody>\n",
       "</table>\n",
       "</div>"
      ],
      "text/plain": [
       "                  ID      year   loan_amount  rate_of_interest  \\\n",
       "count  148637.000000  148637.0  1.486370e+05     148637.000000   \n",
       "mean    99223.076542    2019.0  3.311499e+05          4.031900   \n",
       "std     42917.297177       0.0  1.839032e+05          0.488394   \n",
       "min     24890.000000    2019.0  1.650000e+04          0.000000   \n",
       "25%     62056.000000    2019.0  1.965000e+05          3.750000   \n",
       "50%     99223.000000    2019.0  2.965000e+05          3.990000   \n",
       "75%    136391.000000    2019.0  4.365000e+05          4.250000   \n",
       "max    173559.000000    2019.0  3.576500e+06          8.000000   \n",
       "\n",
       "       Interest_rate_spread  Upfront_charges           term  property_value  \\\n",
       "count         148637.000000    148637.000000  148637.000000    1.486370e+05   \n",
       "mean               0.429013      3057.605068     335.141957    4.898744e+05   \n",
       "std                0.445943      2798.209221      58.403709    3.420002e+05   \n",
       "min               -3.638000         0.000000      96.000000    1.800000e+04   \n",
       "25%                0.181400      1250.000000     360.000000    2.880000e+05   \n",
       "50%                0.390400      2596.450000     360.000000    4.180000e+05   \n",
       "75%                0.620100      3890.000000     360.000000    5.980000e+05   \n",
       "max                3.357000     60000.000000     360.000000    1.650800e+07   \n",
       "\n",
       "              income   Credit_Score            LTV         Status  \\\n",
       "count  148637.000000  148637.000000  148637.000000  148637.000000   \n",
       "mean     6884.129389     699.789110      72.771492       0.246318   \n",
       "std      6300.512384     115.880245      17.904972       0.430867   \n",
       "min         0.000000     500.000000       0.967478       0.000000   \n",
       "25%      3840.000000     599.000000      63.297872       0.000000   \n",
       "50%      5760.000000     699.000000      75.135870       0.000000   \n",
       "75%      8280.000000     800.000000      84.722222       0.000000   \n",
       "max    578580.000000     900.000000     149.637681       1.000000   \n",
       "\n",
       "               dtir1  \n",
       "count  148637.000000  \n",
       "mean       37.938252  \n",
       "std         9.663211  \n",
       "min         5.000000  \n",
       "25%        33.000000  \n",
       "50%        39.000000  \n",
       "75%        44.000000  \n",
       "max        61.000000  "
      ]
     },
     "execution_count": 7,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df = df[df[\"LTV\"]  <= 150 ]\n",
    "# df[\"LTV\"]\n",
    "df.describe()\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 8,
   "id": "04db289a",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "148637"
      ]
     },
     "execution_count": 8,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df.to_sql(\"bank\", conn,  if_exists=\"replace\", index=False)\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 9,
   "id": "f8fea45b",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "Index(['ID', 'year', 'loan_limit', 'Gender', 'approv_in_adv', 'loan_type',\n",
       "       'loan_purpose', 'Credit_Worthiness', 'open_credit',\n",
       "       'business_or_commercial', 'loan_amount', 'rate_of_interest',\n",
       "       'Interest_rate_spread', 'Upfront_charges', 'term', 'Neg_ammortization',\n",
       "       'interest_only', 'lump_sum_payment', 'property_value',\n",
       "       'construction_type', 'occupancy_type', 'Secured_by', 'total_units',\n",
       "       'income', 'credit_type', 'Credit_Score', 'co-applicant_credit_type',\n",
       "       'age', 'submission_of_application', 'LTV', 'Region', 'Security_Type',\n",
       "       'Status', 'dtir1'],\n",
       "      dtype='str')"
      ]
     },
     "execution_count": 9,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df.columns"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 10,
   "id": "b239e1fc",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "application/vnd.microsoft.datawrangler.viewer.v0+json": {
       "columns": [
        {
         "name": "index",
         "rawType": "int64",
         "type": "integer"
        },
        {
         "name": "Gender",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "AVG(Status)",
         "rawType": "float64",
         "type": "float"
        }
       ],
       "ref": "79eb21d1-5792-45d4-bbfb-b5280cea7d9b",
       "rows": [
        [
         "0",
         "Female",
         "0.25097219165015777"
        ],
        [
         "1",
         "Joint",
         "0.19156338334420525"
        ],
        [
         "2",
         "Male",
         "0.2617630385487528"
        ],
        [
         "3",
         "Sex Not Available",
         "0.2857749920322958"
        ]
       ],
       "shape": {
        "columns": 2,
        "rows": 4
       }
      },
      "text/html": [
       "<div>\n",
       "<style scoped>\n",
       "    .dataframe tbody tr th:only-of-type {\n",
       "        vertical-align: middle;\n",
       "    }\n",
       "\n",
       "    .dataframe tbody tr th {\n",
       "        vertical-align: top;\n",
       "    }\n",
       "\n",
       "    .dataframe thead th {\n",
       "        text-align: right;\n",
       "    }\n",
       "</style>\n",
       "<table border=\"1\" class=\"dataframe\">\n",
       "  <thead>\n",
       "    <tr style=\"text-align: right;\">\n",
       "      <th></th>\n",
       "      <th>Gender</th>\n",
       "      <th>AVG(Status)</th>\n",
       "    </tr>\n",
       "  </thead>\n",
       "  <tbody>\n",
       "    <tr>\n",
       "      <th>0</th>\n",
       "      <td>Female</td>\n",
       "      <td>0.250972</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>1</th>\n",
       "      <td>Joint</td>\n",
       "      <td>0.191563</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>2</th>\n",
       "      <td>Male</td>\n",
       "      <td>0.261763</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>3</th>\n",
       "      <td>Sex Not Available</td>\n",
       "      <td>0.285775</td>\n",
       "    </tr>\n",
       "  </tbody>\n",
       "</table>\n",
       "</div>"
      ],
      "text/plain": [
       "              Gender  AVG(Status)\n",
       "0             Female     0.250972\n",
       "1              Joint     0.191563\n",
       "2               Male     0.261763\n",
       "3  Sex Not Available     0.285775"
      ]
     },
     "execution_count": 10,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "pd.read_sql(\"SELECT Gender, AVG(Status) FROM bank GROUP BY Gender\", conn)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 11,
   "id": "93f41bd8",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "application/vnd.microsoft.datawrangler.viewer.v0+json": {
       "columns": [
        {
         "name": "index",
         "rawType": "int64",
         "type": "integer"
        },
        {
         "name": "age",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "AVG(rate_of_interest)",
         "rawType": "float64",
         "type": "float"
        }
       ],
       "ref": "bbf6af9c-cd79-486b-abc4-abffdf9f457e",
       "rows": [
        [
         "0",
         "<25",
         "4.116866118175019"
        ],
        [
         "1",
         "55-64",
         "4.052329920993575"
        ],
        [
         "2",
         "65-74",
         "4.038602710654512"
        ],
        [
         "3",
         ">74",
         "4.0362785833798105"
        ],
        [
         "4",
         "45-54",
         "4.034604456664948"
        ],
        [
         "5",
         "35-44",
         "4.011949472786006"
        ],
        [
         "6",
         "25-34",
         "4.011612498693698"
        ]
       ],
       "shape": {
        "columns": 2,
        "rows": 7
       }
      },
      "text/html": [
       "<div>\n",
       "<style scoped>\n",
       "    .dataframe tbody tr th:only-of-type {\n",
       "        vertical-align: middle;\n",
       "    }\n",
       "\n",
       "    .dataframe tbody tr th {\n",
       "        vertical-align: top;\n",
       "    }\n",
       "\n",
       "    .dataframe thead th {\n",
       "        text-align: right;\n",
       "    }\n",
       "</style>\n",
       "<table border=\"1\" class=\"dataframe\">\n",
       "  <thead>\n",
       "    <tr style=\"text-align: right;\">\n",
       "      <th></th>\n",
       "      <th>age</th>\n",
       "      <th>AVG(rate_of_interest)</th>\n",
       "    </tr>\n",
       "  </thead>\n",
       "  <tbody>\n",
       "    <tr>\n",
       "      <th>0</th>\n",
       "      <td>&lt;25</td>\n",
       "      <td>4.116866</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>1</th>\n",
       "      <td>55-64</td>\n",
       "      <td>4.052330</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>2</th>\n",
       "      <td>65-74</td>\n",
       "      <td>4.038603</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>3</th>\n",
       "      <td>&gt;74</td>\n",
       "      <td>4.036279</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>4</th>\n",
       "      <td>45-54</td>\n",
       "      <td>4.034604</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>5</th>\n",
       "      <td>35-44</td>\n",
       "      <td>4.011949</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>6</th>\n",
       "      <td>25-34</td>\n",
       "      <td>4.011612</td>\n",
       "    </tr>\n",
       "  </tbody>\n",
       "</table>\n",
       "</div>"
      ],
      "text/plain": [
       "     age  AVG(rate_of_interest)\n",
       "0    <25               4.116866\n",
       "1  55-64               4.052330\n",
       "2  65-74               4.038603\n",
       "3    >74               4.036279\n",
       "4  45-54               4.034604\n",
       "5  35-44               4.011949\n",
       "6  25-34               4.011612"
      ]
     },
     "execution_count": 11,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "pd.read_sql(\"SELECT age, AVG(rate_of_interest) FROM bank GROUP BY age ORDER BY AVG(rate_of_interest) DESC\", conn)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 12,
   "id": "794d2f1e",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "application/vnd.microsoft.datawrangler.viewer.v0+json": {
       "columns": [
        {
         "name": "index",
         "rawType": "int64",
         "type": "integer"
        },
        {
         "name": "age",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "AVG(Status)",
         "rawType": "float64",
         "type": "float"
        }
       ],
       "ref": "e66439b2-99a6-416b-bd2d-2ce7f8834c81",
       "rows": [
        [
         "0",
         ">74",
         "0.29977691020635805"
        ],
        [
         "1",
         "<25",
         "0.2894540014958863"
        ],
        [
         "2",
         "65-74",
         "0.268219746298172"
        ],
        [
         "3",
         "55-64",
         "0.2587537274432045"
        ],
        [
         "4",
         "45-54",
         "0.2448015122873346"
        ],
        [
         "5",
         "35-44",
         "0.2226488693850186"
        ],
        [
         "6",
         "25-34",
         "0.22175775943149753"
        ]
       ],
       "shape": {
        "columns": 2,
        "rows": 7
       }
      },
      "text/html": [
       "<div>\n",
       "<style scoped>\n",
       "    .dataframe tbody tr th:only-of-type {\n",
       "        vertical-align: middle;\n",
       "    }\n",
       "\n",
       "    .dataframe tbody tr th {\n",
       "        vertical-align: top;\n",
       "    }\n",
       "\n",
       "    .dataframe thead th {\n",
       "        text-align: right;\n",
       "    }\n",
       "</style>\n",
       "<table border=\"1\" class=\"dataframe\">\n",
       "  <thead>\n",
       "    <tr style=\"text-align: right;\">\n",
       "      <th></th>\n",
       "      <th>age</th>\n",
       "      <th>AVG(Status)</th>\n",
       "    </tr>\n",
       "  </thead>\n",
       "  <tbody>\n",
       "    <tr>\n",
       "      <th>0</th>\n",
       "      <td>&gt;74</td>\n",
       "      <td>0.299777</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>1</th>\n",
       "      <td>&lt;25</td>\n",
       "      <td>0.289454</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>2</th>\n",
       "      <td>65-74</td>\n",
       "      <td>0.268220</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>3</th>\n",
       "      <td>55-64</td>\n",
       "      <td>0.258754</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>4</th>\n",
       "      <td>45-54</td>\n",
       "      <td>0.244802</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>5</th>\n",
       "      <td>35-44</td>\n",
       "      <td>0.222649</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>6</th>\n",
       "      <td>25-34</td>\n",
       "      <td>0.221758</td>\n",
       "    </tr>\n",
       "  </tbody>\n",
       "</table>\n",
       "</div>"
      ],
      "text/plain": [
       "     age  AVG(Status)\n",
       "0    >74     0.299777\n",
       "1    <25     0.289454\n",
       "2  65-74     0.268220\n",
       "3  55-64     0.258754\n",
       "4  45-54     0.244802\n",
       "5  35-44     0.222649\n",
       "6  25-34     0.221758"
      ]
     },
     "execution_count": 12,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "pd.read_sql(\"SELECT age, AVG(Status) FROM bank GROUP BY age ORDER BY AVG(Status) DESC\", conn)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 13,
   "id": "84867477",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "Index(['ID', 'year', 'loan_limit', 'Gender', 'approv_in_adv', 'loan_type',\n",
       "       'loan_purpose', 'Credit_Worthiness', 'open_credit',\n",
       "       'business_or_commercial', 'loan_amount', 'rate_of_interest',\n",
       "       'Interest_rate_spread', 'Upfront_charges', 'term', 'Neg_ammortization',\n",
       "       'interest_only', 'lump_sum_payment', 'property_value',\n",
       "       'construction_type', 'occupancy_type', 'Secured_by', 'total_units',\n",
       "       'income', 'credit_type', 'Credit_Score', 'co-applicant_credit_type',\n",
       "       'age', 'submission_of_application', 'LTV', 'Region', 'Security_Type',\n",
       "       'Status', 'dtir1'],\n",
       "      dtype='str')"
      ]
     },
     "execution_count": 13,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df.columns"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 14,
   "id": "9086449d",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "application/vnd.microsoft.datawrangler.viewer.v0+json": {
       "columns": [
        {
         "name": "index",
         "rawType": "int64",
         "type": "integer"
        },
        {
         "name": "Region",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "AVG(Status)",
         "rawType": "float64",
         "type": "float"
        }
       ],
       "ref": "407f0944-b553-486d-899a-2c36fe216a56",
       "rows": [
        [
         "0",
         "North-East",
         "0.3038897893030794"
        ],
        [
         "1",
         "central",
         "0.2747151570951778"
        ],
        [
         "2",
         "south",
         "0.26620211236797703"
        ],
        [
         "3",
         "North",
         "0.2250301164502744"
        ]
       ],
       "shape": {
        "columns": 2,
        "rows": 4
       }
      },
      "text/html": [
       "<div>\n",
       "<style scoped>\n",
       "    .dataframe tbody tr th:only-of-type {\n",
       "        vertical-align: middle;\n",
       "    }\n",
       "\n",
       "    .dataframe tbody tr th {\n",
       "        vertical-align: top;\n",
       "    }\n",
       "\n",
       "    .dataframe thead th {\n",
       "        text-align: right;\n",
       "    }\n",
       "</style>\n",
       "<table border=\"1\" class=\"dataframe\">\n",
       "  <thead>\n",
       "    <tr style=\"text-align: right;\">\n",
       "      <th></th>\n",
       "      <th>Region</th>\n",
       "      <th>AVG(Status)</th>\n",
       "    </tr>\n",
       "  </thead>\n",
       "  <tbody>\n",
       "    <tr>\n",
       "      <th>0</th>\n",
       "      <td>North-East</td>\n",
       "      <td>0.303890</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>1</th>\n",
       "      <td>central</td>\n",
       "      <td>0.274715</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>2</th>\n",
       "      <td>south</td>\n",
       "      <td>0.266202</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>3</th>\n",
       "      <td>North</td>\n",
       "      <td>0.225030</td>\n",
       "    </tr>\n",
       "  </tbody>\n",
       "</table>\n",
       "</div>"
      ],
      "text/plain": [
       "       Region  AVG(Status)\n",
       "0  North-East     0.303890\n",
       "1     central     0.274715\n",
       "2       south     0.266202\n",
       "3       North     0.225030"
      ]
     },
     "execution_count": 14,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "pd.read_sql(\"SELECT Region, AVG(Status) FROM bank GROUP BY Region ORDER BY AVG(Status) DESC\", conn)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 15,
   "id": "5ebd198e",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "application/vnd.microsoft.datawrangler.viewer.v0+json": {
       "columns": [
        {
         "name": "index",
         "rawType": "int64",
         "type": "integer"
        },
        {
         "name": "Credit_Worthiness",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "AVG(Status)",
         "rawType": "float64",
         "type": "float"
        }
       ],
       "ref": "4f0f7228-0b00-4516-9bd7-7e044b4b8a7f",
       "rows": [
        [
         "0",
         "l2",
         "0.3174126205914914"
        ],
        [
         "1",
         "l1",
         "0.24315949239006704"
        ]
       ],
       "shape": {
        "columns": 2,
        "rows": 2
       }
      },
      "text/html": [
       "<div>\n",
       "<style scoped>\n",
       "    .dataframe tbody tr th:only-of-type {\n",
       "        vertical-align: middle;\n",
       "    }\n",
       "\n",
       "    .dataframe tbody tr th {\n",
       "        vertical-align: top;\n",
       "    }\n",
       "\n",
       "    .dataframe thead th {\n",
       "        text-align: right;\n",
       "    }\n",
       "</style>\n",
       "<table border=\"1\" class=\"dataframe\">\n",
       "  <thead>\n",
       "    <tr style=\"text-align: right;\">\n",
       "      <th></th>\n",
       "      <th>Credit_Worthiness</th>\n",
       "      <th>AVG(Status)</th>\n",
       "    </tr>\n",
       "  </thead>\n",
       "  <tbody>\n",
       "    <tr>\n",
       "      <th>0</th>\n",
       "      <td>l2</td>\n",
       "      <td>0.317413</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>1</th>\n",
       "      <td>l1</td>\n",
       "      <td>0.243159</td>\n",
       "    </tr>\n",
       "  </tbody>\n",
       "</table>\n",
       "</div>"
      ],
      "text/plain": [
       "  Credit_Worthiness  AVG(Status)\n",
       "0                l2     0.317413\n",
       "1                l1     0.243159"
      ]
     },
     "execution_count": 15,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "pd.read_sql(\"SELECT Credit_Worthiness, AVG(Status) FROM bank GROUP BY Credit_Worthiness ORDER BY AVG(Status) DESC\", conn)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 16,
   "id": "cb023820",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "application/vnd.microsoft.datawrangler.viewer.v0+json": {
       "columns": [
        {
         "name": "index",
         "rawType": "int64",
         "type": "integer"
        },
        {
         "name": "loan_purpose",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "AVG(Status)",
         "rawType": "float64",
         "type": "float"
        }
       ],
       "ref": "9b480256-e33d-43e7-963c-c9cda2db95ba",
       "rows": [
        [
         "0",
         "p2",
         "0.3299694189602447"
        ],
        [
         "1",
         "p1",
         "0.25868211440984795"
        ],
        [
         "2",
         "p3",
         "0.2500758183926501"
        ],
        [
         "3",
         "p4",
         "0.22968952488729077"
        ]
       ],
       "shape": {
        "columns": 2,
        "rows": 4
       }
      },
      "text/html": [
       "<div>\n",
       "<style scoped>\n",
       "    .dataframe tbody tr th:only-of-type {\n",
       "        vertical-align: middle;\n",
       "    }\n",
       "\n",
       "    .dataframe tbody tr th {\n",
       "        vertical-align: top;\n",
       "    }\n",
       "\n",
       "    .dataframe thead th {\n",
       "        text-align: right;\n",
       "    }\n",
       "</style>\n",
       "<table border=\"1\" class=\"dataframe\">\n",
       "  <thead>\n",
       "    <tr style=\"text-align: right;\">\n",
       "      <th></th>\n",
       "      <th>loan_purpose</th>\n",
       "      <th>AVG(Status)</th>\n",
       "    </tr>\n",
       "  </thead>\n",
       "  <tbody>\n",
       "    <tr>\n",
       "      <th>0</th>\n",
       "      <td>p2</td>\n",
       "      <td>0.329969</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>1</th>\n",
       "      <td>p1</td>\n",
       "      <td>0.258682</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>2</th>\n",
       "      <td>p3</td>\n",
       "      <td>0.250076</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>3</th>\n",
       "      <td>p4</td>\n",
       "      <td>0.229690</td>\n",
       "    </tr>\n",
       "  </tbody>\n",
       "</table>\n",
       "</div>"
      ],
      "text/plain": [
       "  loan_purpose  AVG(Status)\n",
       "0           p2     0.329969\n",
       "1           p1     0.258682\n",
       "2           p3     0.250076\n",
       "3           p4     0.229690"
      ]
     },
     "execution_count": 16,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "pd.read_sql(\"SELECT loan_purpose, AVG(Status) FROM bank GROUP BY loan_purpose ORDER BY AVG(Status) DESC\", conn)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 17,
   "id": "fa20f4f4",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "application/vnd.microsoft.datawrangler.viewer.v0+json": {
       "columns": [
        {
         "name": "index",
         "rawType": "int64",
         "type": "integer"
        },
        {
         "name": "Credit_Score",
         "rawType": "int64",
         "type": "integer"
        },
        {
         "name": "AVG(Status)",
         "rawType": "float64",
         "type": "float"
        }
       ],
       "ref": "08e8dc04-ceca-49f0-b91f-669883b29bf9",
       "rows": [
        [
         "0",
         "873",
         "0.311614730878187"
        ],
        [
         "1",
         "893",
         "0.3103448275862069"
        ],
        [
         "2",
         "882",
         "0.30831099195710454"
        ],
        [
         "3",
         "668",
         "0.30456852791878175"
        ],
        [
         "4",
         "533",
         "0.3028571428571429"
        ],
        [
         "5",
         "779",
         "0.3016759776536313"
        ],
        [
         "6",
         "827",
         "0.3012987012987013"
        ],
        [
         "7",
         "531",
         "0.2966101694915254"
        ],
        [
         "8",
         "560",
         "0.2962962962962963"
        ],
        [
         "9",
         "607",
         "0.29411764705882354"
        ],
        [
         "10",
         "750",
         "0.29396325459317585"
        ],
        [
         "11",
         "830",
         "0.2934472934472934"
        ],
        [
         "12",
         "795",
         "0.29329608938547486"
        ],
        [
         "13",
         "899",
         "0.29261363636363635"
        ],
        [
         "14",
         "900",
         "0.2875318066157761"
        ],
        [
         "15",
         "608",
         "0.28688524590163933"
        ],
        [
         "16",
         "824",
         "0.28651685393258425"
        ],
        [
         "17",
         "629",
         "0.2849462365591398"
        ],
        [
         "18",
         "856",
         "0.2845744680851064"
        ],
        [
         "19",
         "690",
         "0.28370786516853935"
        ],
        [
         "20",
         "543",
         "0.2836676217765043"
        ],
        [
         "21",
         "849",
         "0.2830687830687831"
        ],
        [
         "22",
         "500",
         "0.28291316526610644"
        ],
        [
         "23",
         "879",
         "0.28285714285714286"
        ],
        [
         "24",
         "694",
         "0.2822822822822823"
        ],
        [
         "25",
         "557",
         "0.28212290502793297"
        ],
        [
         "26",
         "819",
         "0.28157894736842104"
        ],
        [
         "27",
         "754",
         "0.28125"
        ],
        [
         "28",
         "501",
         "0.2801120448179272"
        ],
        [
         "29",
         "881",
         "0.2780612244897959"
        ],
        [
         "30",
         "693",
         "0.27794561933534745"
        ],
        [
         "31",
         "583",
         "0.2779291553133515"
        ],
        [
         "32",
         "586",
         "0.2779220779220779"
        ],
        [
         "33",
         "803",
         "0.27586206896551724"
        ],
        [
         "34",
         "545",
         "0.2749326145552561"
        ],
        [
         "35",
         "807",
         "0.2748091603053435"
        ],
        [
         "36",
         "728",
         "0.2746268656716418"
        ],
        [
         "37",
         "606",
         "0.27419354838709675"
        ],
        [
         "38",
         "870",
         "0.2737752161383285"
        ],
        [
         "39",
         "858",
         "0.2737752161383285"
        ],
        [
         "40",
         "746",
         "0.2734375"
        ],
        [
         "41",
         "552",
         "0.27341772151898736"
        ],
        [
         "42",
         "809",
         "0.27297297297297296"
        ],
        [
         "43",
         "760",
         "0.2724867724867725"
        ],
        [
         "44",
         "823",
         "0.272264631043257"
        ],
        [
         "45",
         "887",
         "0.2717391304347826"
        ],
        [
         "46",
         "566",
         "0.2716049382716049"
        ],
        [
         "47",
         "518",
         "0.2713864306784661"
        ],
        [
         "48",
         "585",
         "0.2707774798927614"
        ],
        [
         "49",
         "532",
         "0.2706185567010309"
        ]
       ],
       "shape": {
        "columns": 2,
        "rows": 401
       }
      },
      "text/html": [
       "<div>\n",
       "<style scoped>\n",
       "    .dataframe tbody tr th:only-of-type {\n",
       "        vertical-align: middle;\n",
       "    }\n",
       "\n",
       "    .dataframe tbody tr th {\n",
       "        vertical-align: top;\n",
       "    }\n",
       "\n",
       "    .dataframe thead th {\n",
       "        text-align: right;\n",
       "    }\n",
       "</style>\n",
       "<table border=\"1\" class=\"dataframe\">\n",
       "  <thead>\n",
       "    <tr style=\"text-align: right;\">\n",
       "      <th></th>\n",
       "      <th>Credit_Score</th>\n",
       "      <th>AVG(Status)</th>\n",
       "    </tr>\n",
       "  </thead>\n",
       "  <tbody>\n",
       "    <tr>\n",
       "      <th>0</th>\n",
       "      <td>873</td>\n",
       "      <td>0.311615</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>1</th>\n",
       "      <td>893</td>\n",
       "      <td>0.310345</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>2</th>\n",
       "      <td>882</td>\n",
       "      <td>0.308311</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>3</th>\n",
       "      <td>668</td>\n",
       "      <td>0.304569</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>4</th>\n",
       "      <td>533</td>\n",
       "      <td>0.302857</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>...</th>\n",
       "      <td>...</td>\n",
       "      <td>...</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>396</th>\n",
       "      <td>764</td>\n",
       "      <td>0.193548</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>397</th>\n",
       "      <td>659</td>\n",
       "      <td>0.192612</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>398</th>\n",
       "      <td>528</td>\n",
       "      <td>0.192201</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>399</th>\n",
       "      <td>833</td>\n",
       "      <td>0.190608</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>400</th>\n",
       "      <td>704</td>\n",
       "      <td>0.187845</td>\n",
       "    </tr>\n",
       "  </tbody>\n",
       "</table>\n",
       "<p>401 rows × 2 columns</p>\n",
       "</div>"
      ],
      "text/plain": [
       "     Credit_Score  AVG(Status)\n",
       "0             873     0.311615\n",
       "1             893     0.310345\n",
       "2             882     0.308311\n",
       "3             668     0.304569\n",
       "4             533     0.302857\n",
       "..            ...          ...\n",
       "396           764     0.193548\n",
       "397           659     0.192612\n",
       "398           528     0.192201\n",
       "399           833     0.190608\n",
       "400           704     0.187845\n",
       "\n",
       "[401 rows x 2 columns]"
      ]
     },
     "execution_count": 17,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "pd.read_sql(\"SELECT Credit_Score, AVG(Status) FROM bank GROUP BY Credit_Score ORDER BY AVG(Status) DESC\", conn)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 19,
   "id": "ab8e9b57",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "148637"
      ]
     },
     "execution_count": 19,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df['Credit_Category'] = pd.cut(\n",
    "    df[\"Credit_Score\"],\n",
    "    bins=[500, 600, 700, 800, 900],\n",
    "    labels=[\"Poor\", \"Fair\", \"Good\", \"Excellent\"]\n",
    ")\n",
    "\n",
    "df.to_sql(\"bank\", conn, if_exists= \"replace\", index= False)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 20,
   "id": "bbd23b45",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "application/vnd.microsoft.datawrangler.viewer.v0+json": {
       "columns": [
        {
         "name": "index",
         "rawType": "int64",
         "type": "integer"
        },
        {
         "name": "Credit_Category",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "AVG(Status)",
         "rawType": "float64",
         "type": "float"
        }
       ],
       "ref": "51c7c6f2-d66b-429b-92f1-078a793dce94",
       "rows": [
        [
         "0",
         null,
         "0.28291316526610644"
        ],
        [
         "1",
         "Excellent",
         "0.2518590365341093"
        ],
        [
         "2",
         "Poor",
         "0.24580464716006883"
        ],
        [
         "3",
         "Fair",
         "0.24475599602503156"
        ],
        [
         "4",
         "Good",
         "0.24246877296105804"
        ]
       ],
       "shape": {
        "columns": 2,
        "rows": 5
       }
      },
      "text/html": [
       "<div>\n",
       "<style scoped>\n",
       "    .dataframe tbody tr th:only-of-type {\n",
       "        vertical-align: middle;\n",
       "    }\n",
       "\n",
       "    .dataframe tbody tr th {\n",
       "        vertical-align: top;\n",
       "    }\n",
       "\n",
       "    .dataframe thead th {\n",
       "        text-align: right;\n",
       "    }\n",
       "</style>\n",
       "<table border=\"1\" class=\"dataframe\">\n",
       "  <thead>\n",
       "    <tr style=\"text-align: right;\">\n",
       "      <th></th>\n",
       "      <th>Credit_Category</th>\n",
       "      <th>AVG(Status)</th>\n",
       "    </tr>\n",
       "  </thead>\n",
       "  <tbody>\n",
       "    <tr>\n",
       "      <th>0</th>\n",
       "      <td>NaN</td>\n",
       "      <td>0.282913</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>1</th>\n",
       "      <td>Excellent</td>\n",
       "      <td>0.251859</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>2</th>\n",
       "      <td>Poor</td>\n",
       "      <td>0.245805</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>3</th>\n",
       "      <td>Fair</td>\n",
       "      <td>0.244756</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>4</th>\n",
       "      <td>Good</td>\n",
       "      <td>0.242469</td>\n",
       "    </tr>\n",
       "  </tbody>\n",
       "</table>\n",
       "</div>"
      ],
      "text/plain": [
       "  Credit_Category  AVG(Status)\n",
       "0             NaN     0.282913\n",
       "1       Excellent     0.251859\n",
       "2            Poor     0.245805\n",
       "3            Fair     0.244756\n",
       "4            Good     0.242469"
      ]
     },
     "execution_count": 20,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "pd.read_sql(\"SELECT Credit_Category, AVG(Status) FROM bank GROUP BY Credit_Category ORDER BY AVG(Status) DESC\", conn)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "83426432",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "application/vnd.microsoft.datawrangler.viewer.v0+json": {
       "columns": [
        {
         "name": "index",
         "rawType": "str",
         "type": "string"
        },
        {
         "name": "ID",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "year",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "loan_amount",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "rate_of_interest",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "Interest_rate_spread",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "Upfront_charges",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "term",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "property_value",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "income",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "Credit_Score",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "LTV",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "Status",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "dtir1",
         "rawType": "float64",
         "type": "float"
        }
       ],
       "ref": "2e6affde-25be-48be-ac09-8506316816cc",
       "rows": [
        [
         "count",
         "148637.0",
         "148637.0",
         "148637.0",
         "148637.0",
         "148637.0",
         "148637.0",
         "148637.0",
         "148637.0",
         "148637.0",
         "148637.0",
         "148637.0",
         "148637.0",
         "148637.0"
        ],
        [
         "mean",
         "99223.07654217994",
         "2019.0",
         "331149.8516520113",
         "4.031900267093658",
         "0.4290131743778467",
         "3057.6050676480286",
         "335.1419565787792",
         "489874.4323418799",
         "6884.129389048488",
         "699.7891103830136",
         "72.7714924821453",
         "0.24631821148166338",
         "37.93825225213103"
        ],
        [
         "std",
         "42917.297177329645",
         "0.0",
         "183903.17190049504",
         "0.4883939537139294",
         "0.44594300276093835",
         "2798.2092206893562",
         "58.40370898453653",
         "342000.22190477327",
         "6300.512384383062",
         "115.88024527857391",
         "17.904971975991327",
         "0.4308674960688758",
         "9.663210778900366"
        ],
        [
         "min",
         "24890.0",
         "2019.0",
         "16500.0",
         "0.0",
         "-3.638",
         "0.0",
         "96.0",
         "18000.0",
         "0.0",
         "500.0",
         "0.967478198",
         "0.0",
         "5.0"
        ],
        [
         "25%",
         "62056.0",
         "2019.0",
         "196500.0",
         "3.75",
         "0.1814",
         "1250.0",
         "360.0",
         "288000.0",
         "3840.0",
         "599.0",
         "63.29787234",
         "0.0",
         "33.0"
        ],
        [
         "50%",
         "99223.0",
         "2019.0",
         "296500.0",
         "3.99",
         "0.3904",
         "2596.45",
         "360.0",
         "418000.0",
         "5760.0",
         "699.0",
         "75.13586957",
         "0.0",
         "39.0"
        ],
        [
         "75%",
         "136391.0",
         "2019.0",
         "436500.0",
         "4.25",
         "0.6201",
         "3890.0",
         "360.0",
         "598000.0",
         "8280.0",
         "800.0",
         "84.72222222",
         "0.0",
         "44.0"
        ],
        [
         "max",
         "173559.0",
         "2019.0",
         "3576500.0",
         "8.0",
         "3.357",
         "60000.0",
         "360.0",
         "16508000.0",
         "578580.0",
         "900.0",
         "149.6376812",
         "1.0",
         "61.0"
        ]
       ],
       "shape": {
        "columns": 13,
        "rows": 8
       }
      },
      "text/html": [
       "<div>\n",
       "<style scoped>\n",
       "    .dataframe tbody tr th:only-of-type {\n",
       "        vertical-align: middle;\n",
       "    }\n",
       "\n",
       "    .dataframe tbody tr th {\n",
       "        vertical-align: top;\n",
       "    }\n",
       "\n",
       "    .dataframe thead th {\n",
       "        text-align: right;\n",
       "    }\n",
       "</style>\n",
       "<table border=\"1\" class=\"dataframe\">\n",
       "  <thead>\n",
       "    <tr style=\"text-align: right;\">\n",
       "      <th></th>\n",
       "      <th>ID</th>\n",
       "      <th>year</th>\n",
       "      <th>loan_amount</th>\n",
       "      <th>rate_of_interest</th>\n",
       "      <th>Interest_rate_spread</th>\n",
       "      <th>Upfront_charges</th>\n",
       "      <th>term</th>\n",
       "      <th>property_value</th>\n",
       "      <th>income</th>\n",
       "      <th>Credit_Score</th>\n",
       "      <th>LTV</th>\n",
       "      <th>Status</th>\n",
       "      <th>dtir1</th>\n",
       "    </tr>\n",
       "  </thead>\n",
       "  <tbody>\n",
       "    <tr>\n",
       "      <th>count</th>\n",
       "      <td>148637.000000</td>\n",
       "      <td>148637.0</td>\n",
       "      <td>1.486370e+05</td>\n",
       "      <td>148637.000000</td>\n",
       "      <td>148637.000000</td>\n",
       "      <td>148637.000000</td>\n",
       "      <td>148637.000000</td>\n",
       "      <td>1.486370e+05</td>\n",
       "      <td>148637.000000</td>\n",
       "      <td>148637.000000</td>\n",
       "      <td>148637.000000</td>\n",
       "      <td>148637.000000</td>\n",
       "      <td>148637.000000</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>mean</th>\n",
       "      <td>99223.076542</td>\n",
       "      <td>2019.0</td>\n",
       "      <td>3.311499e+05</td>\n",
       "      <td>4.031900</td>\n",
       "      <td>0.429013</td>\n",
       "      <td>3057.605068</td>\n",
       "      <td>335.141957</td>\n",
       "      <td>4.898744e+05</td>\n",
       "      <td>6884.129389</td>\n",
       "      <td>699.789110</td>\n",
       "      <td>72.771492</td>\n",
       "      <td>0.246318</td>\n",
       "      <td>37.938252</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>std</th>\n",
       "      <td>42917.297177</td>\n",
       "      <td>0.0</td>\n",
       "      <td>1.839032e+05</td>\n",
       "      <td>0.488394</td>\n",
       "      <td>0.445943</td>\n",
       "      <td>2798.209221</td>\n",
       "      <td>58.403709</td>\n",
       "      <td>3.420002e+05</td>\n",
       "      <td>6300.512384</td>\n",
       "      <td>115.880245</td>\n",
       "      <td>17.904972</td>\n",
       "      <td>0.430867</td>\n",
       "      <td>9.663211</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>min</th>\n",
       "      <td>24890.000000</td>\n",
       "      <td>2019.0</td>\n",
       "      <td>1.650000e+04</td>\n",
       "      <td>0.000000</td>\n",
       "      <td>-3.638000</td>\n",
       "      <td>0.000000</td>\n",
       "      <td>96.000000</td>\n",
       "      <td>1.800000e+04</td>\n",
       "      <td>0.000000</td>\n",
       "      <td>500.000000</td>\n",
       "      <td>0.967478</td>\n",
       "      <td>0.000000</td>\n",
       "      <td>5.000000</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>25%</th>\n",
       "      <td>62056.000000</td>\n",
       "      <td>2019.0</td>\n",
       "      <td>1.965000e+05</td>\n",
       "      <td>3.750000</td>\n",
       "      <td>0.181400</td>\n",
       "      <td>1250.000000</td>\n",
       "      <td>360.000000</td>\n",
       "      <td>2.880000e+05</td>\n",
       "      <td>3840.000000</td>\n",
       "      <td>599.000000</td>\n",
       "      <td>63.297872</td>\n",
       "      <td>0.000000</td>\n",
       "      <td>33.000000</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>50%</th>\n",
       "      <td>99223.000000</td>\n",
       "      <td>2019.0</td>\n",
       "      <td>2.965000e+05</td>\n",
       "      <td>3.990000</td>\n",
       "      <td>0.390400</td>\n",
       "      <td>2596.450000</td>\n",
       "      <td>360.000000</td>\n",
       "      <td>4.180000e+05</td>\n",
       "      <td>5760.000000</td>\n",
       "      <td>699.000000</td>\n",
       "      <td>75.135870</td>\n",
       "      <td>0.000000</td>\n",
       "      <td>39.000000</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>75%</th>\n",
       "      <td>136391.000000</td>\n",
       "      <td>2019.0</td>\n",
       "      <td>4.365000e+05</td>\n",
       "      <td>4.250000</td>\n",
       "      <td>0.620100</td>\n",
       "      <td>3890.000000</td>\n",
       "      <td>360.000000</td>\n",
       "      <td>5.980000e+05</td>\n",
       "      <td>8280.000000</td>\n",
       "      <td>800.000000</td>\n",
       "      <td>84.722222</td>\n",
       "      <td>0.000000</td>\n",
       "      <td>44.000000</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>max</th>\n",
       "      <td>173559.000000</td>\n",
       "      <td>2019.0</td>\n",
       "      <td>3.576500e+06</td>\n",
       "      <td>8.000000</td>\n",
       "      <td>3.357000</td>\n",
       "      <td>60000.000000</td>\n",
       "      <td>360.000000</td>\n",
       "      <td>1.650800e+07</td>\n",
       "      <td>578580.000000</td>\n",
       "      <td>900.000000</td>\n",
       "      <td>149.637681</td>\n",
       "      <td>1.000000</td>\n",
       "      <td>61.000000</td>\n",
       "    </tr>\n",
       "  </tbody>\n",
       "</table>\n",
       "</div>"
      ],
      "text/plain": [
       "                  ID      year   loan_amount  rate_of_interest  \\\n",
       "count  148637.000000  148637.0  1.486370e+05     148637.000000   \n",
       "mean    99223.076542    2019.0  3.311499e+05          4.031900   \n",
       "std     42917.297177       0.0  1.839032e+05          0.488394   \n",
       "min     24890.000000    2019.0  1.650000e+04          0.000000   \n",
       "25%     62056.000000    2019.0  1.965000e+05          3.750000   \n",
       "50%     99223.000000    2019.0  2.965000e+05          3.990000   \n",
       "75%    136391.000000    2019.0  4.365000e+05          4.250000   \n",
       "max    173559.000000    2019.0  3.576500e+06          8.000000   \n",
       "\n",
       "       Interest_rate_spread  Upfront_charges           term  property_value  \\\n",
       "count         148637.000000    148637.000000  148637.000000    1.486370e+05   \n",
       "mean               0.429013      3057.605068     335.141957    4.898744e+05   \n",
       "std                0.445943      2798.209221      58.403709    3.420002e+05   \n",
       "min               -3.638000         0.000000      96.000000    1.800000e+04   \n",
       "25%                0.181400      1250.000000     360.000000    2.880000e+05   \n",
       "50%                0.390400      2596.450000     360.000000    4.180000e+05   \n",
       "75%                0.620100      3890.000000     360.000000    5.980000e+05   \n",
       "max                3.357000     60000.000000     360.000000    1.650800e+07   \n",
       "\n",
       "              income   Credit_Score            LTV         Status  \\\n",
       "count  148637.000000  148637.000000  148637.000000  148637.000000   \n",
       "mean     6884.129389     699.789110      72.771492       0.246318   \n",
       "std      6300.512384     115.880245      17.904972       0.430867   \n",
       "min         0.000000     500.000000       0.967478       0.000000   \n",
       "25%      3840.000000     599.000000      63.297872       0.000000   \n",
       "50%      5760.000000     699.000000      75.135870       0.000000   \n",
       "75%      8280.000000     800.000000      84.722222       0.000000   \n",
       "max    578580.000000     900.000000     149.637681       1.000000   \n",
       "\n",
       "               dtir1  \n",
       "count  148637.000000  \n",
       "mean       37.938252  \n",
       "std         9.663211  \n",
       "min         5.000000  \n",
       "25%        33.000000  \n",
       "50%        39.000000  \n",
       "75%        44.000000  \n",
       "max        61.000000  "
      ]
     },
     "execution_count": 22,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df[\"Income Category \"]"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.2"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
