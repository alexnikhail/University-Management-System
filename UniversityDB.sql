-- ============================================================
-- UniversityDB — Full Schema, Views, Procedure & Triggers
-- Consolidated reference (DBMS CIA 3)
-- ============================================================

-- ------------------------------------------------------------
-- TABLES
-- ------------------------------------------------------------

CREATE TABLE `department` (
  `D_Id` int NOT NULL AUTO_INCREMENT,
  `D_Name` varchar(100) NOT NULL,
  PRIMARY KEY (`D_Id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `hostel` (
  `Hostel_Id` int NOT NULL AUTO_INCREMENT,
  `Hostel_Name` varchar(100) NOT NULL,
  `No_Of_Seats` int NOT NULL,
  `Occupied_Seats` int DEFAULT '0',
  PRIMARY KEY (`Hostel_Id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `faculty` (
  `F_Id` int NOT NULL AUTO_INCREMENT,
  `Name` varchar(100) NOT NULL,
  `Department` varchar(100) DEFAULT NULL,
  `Salary` decimal(12,2) DEFAULT NULL,
  `D_Id` int DEFAULT NULL,
  PRIMARY KEY (`F_Id`),
  KEY `D_Id` (`D_Id`),
  CONSTRAINT `faculty_ibfk_1` FOREIGN KEY (`D_Id`) REFERENCES `department` (`D_Id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `faculty_mobile` (
  `F_Id` int NOT NULL,
  `Mobile_No` varchar(15) NOT NULL,
  PRIMARY KEY (`F_Id`,`Mobile_No`),
  CONSTRAINT `faculty_mobile_ibfk_1` FOREIGN KEY (`F_Id`) REFERENCES `faculty` (`F_Id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `student` (
  `Student_Id` int NOT NULL AUTO_INCREMENT,
  `F_Name` varchar(50) NOT NULL,
  `L_Name` varchar(50) DEFAULT NULL,
  `Phone_No` varchar(15) DEFAULT NULL,
  `Dob` date DEFAULT NULL,
  `City` varchar(50) DEFAULT NULL,
  `State` varchar(50) DEFAULT NULL,
  `Pincode` varchar(10) DEFAULT NULL,
  `Hostel_Id` int DEFAULT NULL,
  `D_Id` int DEFAULT NULL,
  PRIMARY KEY (`Student_Id`),
  KEY `Hostel_Id` (`Hostel_Id`),
  KEY `D_Id` (`D_Id`),
  CONSTRAINT `student_ibfk_1` FOREIGN KEY (`Hostel_Id`) REFERENCES `hostel` (`Hostel_Id`) ON DELETE SET NULL,
  CONSTRAINT `student_ibfk_2` FOREIGN KEY (`D_Id`) REFERENCES `department` (`D_Id`) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `course` (
  `Course_Id` int NOT NULL AUTO_INCREMENT,
  `Course_Name` varchar(100) NOT NULL,
  `Duration` varchar(20) DEFAULT NULL,
  `D_Id` int DEFAULT NULL,
  PRIMARY KEY (`Course_Id`),
  KEY `D_Id` (`D_Id`),
  CONSTRAINT `course_ibfk_1` FOREIGN KEY (`D_Id`) REFERENCES `department` (`D_Id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `exams` (
  `Exam_Code` varchar(20) NOT NULL,
  `Exam_Date` date DEFAULT NULL,
  `Exam_Time` varchar(20) DEFAULT NULL,
  `Room` varchar(20) DEFAULT NULL,
  `D_Id` int DEFAULT NULL,
  PRIMARY KEY (`Exam_Code`),
  KEY `D_Id` (`D_Id`),
  CONSTRAINT `exams_ibfk_1` FOREIGN KEY (`D_Id`) REFERENCES `department` (`D_Id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `student_course` (
  `Student_Id` int NOT NULL,
  `Course_Id` int NOT NULL,
  PRIMARY KEY (`Student_Id`,`Course_Id`),
  KEY `Course_Id` (`Course_Id`),
  CONSTRAINT `student_course_ibfk_1` FOREIGN KEY (`Student_Id`) REFERENCES `student` (`Student_Id`) ON DELETE CASCADE,
  CONSTRAINT `student_course_ibfk_2` FOREIGN KEY (`Course_Id`) REFERENCES `course` (`Course_Id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `subjects` (
  `Subject_Id` int NOT NULL AUTO_INCREMENT,
  `Subject_Name` varchar(100) NOT NULL,
  `F_Id` int DEFAULT NULL,
  PRIMARY KEY (`Subject_Id`),
  KEY `F_Id` (`F_Id`),
  CONSTRAINT `subjects_ibfk_1` FOREIGN KEY (`F_Id`) REFERENCES `faculty` (`F_Id`) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;


-- ------------------------------------------------------------
-- VIEWS
-- ------------------------------------------------------------

CREATE VIEW `hosteloccupancyview` AS
SELECT
    hostel.Hostel_Id,
    hostel.Hostel_Name,
    hostel.No_Of_Seats,
    hostel.Occupied_Seats,
    (hostel.No_Of_Seats - hostel.Occupied_Seats) AS Vacant_Seats,
    (CASE WHEN hostel.Occupied_Seats >= hostel.No_Of_Seats THEN 'FULL' ELSE 'AVAILABLE' END) AS Status
FROM hostel;

CREATE VIEW `studentdepthostelview` AS
SELECT
    s.Student_Id,
    CONCAT(s.F_Name, ' ', IFNULL(s.L_Name, '')) AS Full_Name,
    d.D_Name AS Department,
    IFNULL(h.Hostel_Name, 'Unassigned') AS Hostel
FROM student s
LEFT JOIN department d ON s.D_Id = d.D_Id
LEFT JOIN hostel h ON s.Hostel_Id = h.Hostel_Id;


-- ------------------------------------------------------------
-- STORED PROCEDURE (Cursor Demo)
-- ------------------------------------------------------------

DELIMITER $$

CREATE PROCEDURE `DeptStudentAudit`()
BEGIN
    DECLARE done INT DEFAULT FALSE;
    DECLARE v_d_id INT;
    DECLARE v_d_name VARCHAR(100);
    DECLARE v_count INT;
    DECLARE cur_dept CURSOR FOR SELECT D_Id, D_Name FROM Department;
    DECLARE CONTINUE HANDLER FOR NOT FOUND SET done = TRUE;

    OPEN cur_dept;
    read_loop: LOOP
        FETCH cur_dept INTO v_d_id, v_d_name;
        IF done THEN
            LEAVE read_loop;
        END IF;
        SELECT COUNT(*) INTO v_count FROM Student WHERE D_Id = v_d_id;
        SELECT CONCAT('Department: ', v_d_name, ' | Enrolled Students: ', v_count) AS Audit_Summary;
    END LOOP;
    CLOSE cur_dept;
END$$

DELIMITER ;


-- ------------------------------------------------------------
-- TRIGGERS (on `student`)
-- ------------------------------------------------------------

DELIMITER $$

-- Blocks enrollment if the target hostel has no vacant seats
CREATE TRIGGER `trg_check_hostel_seats`
BEFORE INSERT ON `student`
FOR EACH ROW
BEGIN
    DECLARE v_seats INT;
    DECLARE v_occupied INT;
    IF NEW.Hostel_Id IS NOT NULL THEN
        SELECT No_Of_Seats, Occupied_Seats INTO v_seats, v_occupied
        FROM Hostel WHERE Hostel_Id = NEW.Hostel_Id;
        IF v_occupied >= v_seats THEN
            SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'Hostel Allocation Failed: No vacant seats available in this hostel.';
        END IF;
    END IF;
END$$

-- Increments hostel occupancy on new student enrollment
CREATE TRIGGER `trg_student_insert_hostel`
AFTER INSERT ON `student`
FOR EACH ROW
BEGIN
    IF NEW.Hostel_Id IS NOT NULL THEN
        UPDATE Hostel SET Occupied_Seats = Occupied_Seats + 1
        WHERE Hostel_Id = NEW.Hostel_Id;
    END IF;
END$$

-- Decrements hostel occupancy on student removal (clamped at 0)
CREATE TRIGGER `trg_student_delete_hostel`
AFTER DELETE ON `student`
FOR EACH ROW
BEGIN
    IF OLD.Hostel_Id IS NOT NULL THEN
        UPDATE Hostel SET Occupied_Seats = GREATEST(Occupied_Seats - 1, 0)
        WHERE Hostel_Id = OLD.Hostel_Id;
    END IF;
END$$

DELIMITER ;


-- ------------------------------------------------------------
-- ONE-TIME OCCUPANCY RESYNC (run if counts ever drift)
-- ------------------------------------------------------------
-- UPDATE Hostel h
-- SET Occupied_Seats = (
--     SELECT COUNT(*) FROM Student s WHERE s.Hostel_Id = h.Hostel_Id
-- );
