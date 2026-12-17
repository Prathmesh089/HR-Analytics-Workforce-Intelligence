DROP TABLE IF EXISTS employees;

CREATE TABLE employees (
    EmpID                     TEXT PRIMARY KEY,
    Age                       INTEGER CHECK (Age BETWEEN 16 AND 70),
    AgeGroup                  TEXT,
    Attrition                 TEXT NOT NULL CHECK (Attrition IN ('Yes','No')),
    BusinessTravel            TEXT,
    DailyRate                 INTEGER,
    Department                TEXT NOT NULL,
    DistanceFromHome          INTEGER,
    Education                 INTEGER CHECK (Education BETWEEN 1 AND 5),
    EducationField            TEXT,
    EmployeeNumber            INTEGER,
    EnvironmentSatisfaction   INTEGER,
    Gender                    TEXT,
    HourlyRate                INTEGER,
    JobInvolvement            INTEGER,
    JobLevel                  INTEGER,
    JobRole                   TEXT NOT NULL,
    JobSatisfaction           INTEGER,
    MaritalStatus             TEXT,
    MonthlyIncome             INTEGER CHECK (MonthlyIncome > 0),
    SalarySlab                TEXT,
    MonthlyRate               INTEGER,
    NumCompaniesWorked        INTEGER,
    OverTime                  TEXT,
    PercentSalaryHike         INTEGER,
    PerformanceRating         INTEGER,
    RelationshipSatisfaction  INTEGER,
    StockOptionLevel          INTEGER,
    TotalWorkingYears         INTEGER,
    TrainingTimesLastYear     INTEGER,
    WorkLifeBalance           INTEGER,
    YearsAtCompany            INTEGER,
    YearsInCurrentRole        INTEGER,
    YearsSinceLastPromotion   INTEGER,
    YearsWithCurrManager      INTEGER,
    Attrition_Flag            INTEGER NOT NULL,
    Tenure_Band               TEXT,
    Distance_Band             TEXT,
    Education_Level           TEXT,
    Job_Satisfaction_Level    TEXT,
    Work_Life_Balance_Level   TEXT,
    Satisfaction_Score        REAL,
    Promotion_Wait_Band       TEXT
);

CREATE INDEX idx_employees_department ON employees (Department);
CREATE INDEX idx_employees_jobrole ON employees (JobRole);
CREATE INDEX idx_employees_attrition ON employees (Attrition);
CREATE INDEX idx_employees_overtime ON employees (OverTime);
CREATE INDEX idx_employees_tenure_band ON employees (Tenure_Band);
