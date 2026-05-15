/*
SQLyog Community v13.0.1 (64 bit)
MySQL - 8.0.33 : Database - disaster_management
*********************************************************************
*/

/*!40101 SET NAMES utf8 */;

/*!40101 SET SQL_MODE=''*/;

/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;
CREATE DATABASE /*!32312 IF NOT EXISTS*/`disaster_management` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci */ /*!80016 DEFAULT ENCRYPTION='N' */;

USE `disaster_management`;

/*Table structure for table `auth_group` */

DROP TABLE IF EXISTS `auth_group`;

CREATE TABLE `auth_group` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(150) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `auth_group` */

/*Table structure for table `auth_group_permissions` */

DROP TABLE IF EXISTS `auth_group_permissions`;

CREATE TABLE `auth_group_permissions` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `group_id` int NOT NULL,
  `permission_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  KEY `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` (`permission_id`),
  CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `auth_group_permissions` */

/*Table structure for table `auth_permission` */

DROP TABLE IF EXISTS `auth_permission`;

CREATE TABLE `auth_permission` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(255) NOT NULL,
  `content_type_id` int NOT NULL,
  `codename` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`),
  CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `auth_permission` */

/*Table structure for table `auth_user` */

DROP TABLE IF EXISTS `auth_user`;

CREATE TABLE `auth_user` (
  `id` int NOT NULL AUTO_INCREMENT,
  `password` varchar(128) NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) NOT NULL,
  `first_name` varchar(150) NOT NULL,
  `last_name` varchar(150) NOT NULL,
  `email` varchar(254) NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `auth_user` */

insert  into `auth_user`(`id`,`password`,`last_login`,`is_superuser`,`username`,`first_name`,`last_name`,`email`,`is_staff`,`is_active`,`date_joined`) values 
(1,'pbkdf2_sha256$260000$Zut5IgJtPCwyoTMqcc3aku$aFy2U7TQvJ7xi9J7vnbLqKwkwntbNIyzUQbRNqwGaPM=','2024-02-24 04:56:57.885247',1,'admin','','','admin@gmail.com',1,1,'2024-02-13 04:08:53.658931');

/*Table structure for table `auth_user_groups` */

DROP TABLE IF EXISTS `auth_user_groups`;

CREATE TABLE `auth_user_groups` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `group_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_groups_user_id_group_id_94350c0c_uniq` (`user_id`,`group_id`),
  KEY `auth_user_groups_group_id_97559544_fk_auth_group_id` (`group_id`),
  CONSTRAINT `auth_user_groups_group_id_97559544_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`),
  CONSTRAINT `auth_user_groups_user_id_6a12ed8b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `auth_user_groups` */

/*Table structure for table `auth_user_user_permissions` */

DROP TABLE IF EXISTS `auth_user_user_permissions`;

CREATE TABLE `auth_user_user_permissions` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `permission_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_user_permissions_user_id_permission_id_14a6b632_uniq` (`user_id`,`permission_id`),
  KEY `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` (`permission_id`),
  CONSTRAINT `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  CONSTRAINT `auth_user_user_permissions_user_id_a95ead1b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `auth_user_user_permissions` */

/*Table structure for table `disaster_managementapp_camp` */

DROP TABLE IF EXISTS `disaster_managementapp_camp`;

CREATE TABLE `disaster_managementapp_camp` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `Camp_Name` varchar(100) NOT NULL,
  `Place` varchar(100) NOT NULL,
  `Post` varchar(100) NOT NULL,
  `Pin` varchar(100) NOT NULL,
  `Phone` bigint NOT NULL,
  `Latitude` varchar(100) NOT NULL,
  `Longitude` varchar(100) NOT NULL,
  `Email` varchar(100) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `disaster_managementapp_camp` */

insert  into `disaster_managementapp_camp`(`id`,`Camp_Name`,`Place`,`Post`,`Pin`,`Phone`,`Latitude`,`Longitude`,`Email`) values 
(1,'AWH','kallai','awh','673014',8891423704,'11.2586','75.7857','admin@gmail.com'),
(2,'Ganapath school','kallai','awh','673007',9995201995,'11.2586','75.7857','anju@gmail.com');

/*Table structure for table `disaster_managementapp_camp_coordinator` */

DROP TABLE IF EXISTS `disaster_managementapp_camp_coordinator`;

CREATE TABLE `disaster_managementapp_camp_coordinator` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `First_name` varchar(100) NOT NULL,
  `Last_name` varchar(100) NOT NULL,
  `Phone` bigint NOT NULL,
  `Place` varchar(100) NOT NULL,
  `Post` varchar(100) NOT NULL,
  `Pin` varchar(100) NOT NULL,
  `Gender` varchar(100) NOT NULL,
  `Email` varchar(100) NOT NULL,
  `DOB` date NOT NULL,
  `Camp_id` bigint NOT NULL,
  `LOGIN_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `disaster_managementA_Camp_id_f86270a2_fk_disaster_` (`Camp_id`),
  KEY `disaster_managementA_LOGIN_id_02d030cb_fk_disaster_` (`LOGIN_id`),
  CONSTRAINT `disaster_managementA_Camp_id_f86270a2_fk_disaster_` FOREIGN KEY (`Camp_id`) REFERENCES `disaster_managementapp_camp` (`id`),
  CONSTRAINT `disaster_managementA_LOGIN_id_02d030cb_fk_disaster_` FOREIGN KEY (`LOGIN_id`) REFERENCES `disaster_managementapp_login` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `disaster_managementapp_camp_coordinator` */

insert  into `disaster_managementapp_camp_coordinator`(`id`,`First_name`,`Last_name`,`Phone`,`Place`,`Post`,`Pin`,`Gender`,`Email`,`DOB`,`Camp_id`,`LOGIN_id`) values 
(1,'anagha','p',7306062742,'civil','iqra','673009','F','anagha@gmail.com','2004-02-21',1,2),
(2,'abhishek','p',8714420387,'balussery','balussery','673011','M','abhishek@gmail.com','2003-06-05',2,3);

/*Table structure for table `disaster_managementapp_complaint` */

DROP TABLE IF EXISTS `disaster_managementapp_complaint`;

CREATE TABLE `disaster_managementapp_complaint` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `Complaint` varchar(100) NOT NULL,
  `Date` date NOT NULL,
  `Reply` varchar(100) NOT NULL,
  `LOGIN_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `disaster_managementA_LOGIN_id_2dfce1ea_fk_disaster_` (`LOGIN_id`),
  CONSTRAINT `disaster_managementA_LOGIN_id_2dfce1ea_fk_disaster_` FOREIGN KEY (`LOGIN_id`) REFERENCES `disaster_managementapp_login` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `disaster_managementapp_complaint` */

insert  into `disaster_managementapp_complaint`(`id`,`Complaint`,`Date`,`Reply`,`LOGIN_id`) values 
(1,'aaaa','2024-02-13','pending',7),
(2,'yeyyetette','2024-02-24','pending',8),
(3,'hhhhhh','2024-02-24','pending',8);

/*Table structure for table `disaster_managementapp_disaster_alert` */

DROP TABLE IF EXISTS `disaster_managementapp_disaster_alert`;

CREATE TABLE `disaster_managementapp_disaster_alert` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `Alert` varchar(100) NOT NULL,
  `Date` date NOT NULL,
  `Latitude` double NOT NULL,
  `Longitude` double NOT NULL,
  `emergency_response_team_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `disaster_managementA_emergency_response_t_1e40d61a_fk_disaster_` (`emergency_response_team_id`),
  CONSTRAINT `disaster_managementA_emergency_response_t_1e40d61a_fk_disaster_` FOREIGN KEY (`emergency_response_team_id`) REFERENCES `disaster_managementapp_emergency_response_team` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `disaster_managementapp_disaster_alert` */

/*Table structure for table `disaster_managementapp_emergency_request` */

DROP TABLE IF EXISTS `disaster_managementapp_emergency_request`;

CREATE TABLE `disaster_managementapp_emergency_request` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `Request` varchar(100) NOT NULL,
  `Status` varchar(100) NOT NULL,
  `Date` date NOT NULL,
  `Time` datetime(6) NOT NULL,
  `Public_id` bigint NOT NULL,
  `Latitude` varchar(100) NOT NULL,
  `Longitude` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `disaster_managementA_Public_id_ac188428_fk_disaster_` (`Public_id`),
  CONSTRAINT `disaster_managementA_Public_id_ac188428_fk_disaster_` FOREIGN KEY (`Public_id`) REFERENCES `disaster_managementapp_public` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `disaster_managementapp_emergency_request` */

insert  into `disaster_managementapp_emergency_request`(`id`,`Request`,`Status`,`Date`,`Time`,`Public_id`,`Latitude`,`Longitude`) values 
(1,'aaaaaaaaaa','Pending','2024-02-13','2024-02-13 12:41:15.738834',1,'',''),
(2,'hlooo','Pending','2024-02-24','2024-02-24 10:55:25.343297',2,'','');

/*Table structure for table `disaster_managementapp_emergency_response_team` */

DROP TABLE IF EXISTS `disaster_managementapp_emergency_response_team`;

CREATE TABLE `disaster_managementapp_emergency_response_team` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `Groupname` varchar(100) NOT NULL,
  `Phoneno1` bigint NOT NULL,
  `Phoneno2` bigint NOT NULL,
  `Leadername` varchar(100) NOT NULL,
  `Email` varchar(100) NOT NULL,
  `Camp_id` bigint NOT NULL,
  `LOGIN_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `disaster_managementA_Camp_id_74626e16_fk_disaster_` (`Camp_id`),
  KEY `disaster_managementA_LOGIN_id_aa777256_fk_disaster_` (`LOGIN_id`),
  CONSTRAINT `disaster_managementA_Camp_id_74626e16_fk_disaster_` FOREIGN KEY (`Camp_id`) REFERENCES `disaster_managementapp_camp` (`id`),
  CONSTRAINT `disaster_managementA_LOGIN_id_aa777256_fk_disaster_` FOREIGN KEY (`LOGIN_id`) REFERENCES `disaster_managementapp_login` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `disaster_managementapp_emergency_response_team` */

insert  into `disaster_managementapp_emergency_response_team`(`id`,`Groupname`,`Phoneno1`,`Phoneno2`,`Leadername`,`Email`,`Camp_id`,`LOGIN_id`) values 
(1,'NAAS',8891423704,6238277245,'Sarga','sarga@gmail.com',1,6);

/*Table structure for table `disaster_managementapp_goods` */

DROP TABLE IF EXISTS `disaster_managementapp_goods`;

CREATE TABLE `disaster_managementapp_goods` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `Quantity` varchar(100) NOT NULL,
  `Date` date NOT NULL,
  `Public_id` bigint NOT NULL,
  `NEEDS_id` bigint NOT NULL,
  `status` varchar(20) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `disaster_managementA_Public_id_59b58a70_fk_disaster_` (`Public_id`),
  KEY `disaster_managementA_NEEDS_id_17d4c875_fk_disaster_` (`NEEDS_id`),
  CONSTRAINT `disaster_managementA_NEEDS_id_17d4c875_fk_disaster_` FOREIGN KEY (`NEEDS_id`) REFERENCES `disaster_managementapp_needs` (`id`),
  CONSTRAINT `disaster_managementA_Public_id_59b58a70_fk_disaster_` FOREIGN KEY (`Public_id`) REFERENCES `disaster_managementapp_public` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `disaster_managementapp_goods` */

/*Table structure for table `disaster_managementapp_guildline` */

DROP TABLE IF EXISTS `disaster_managementapp_guildline`;

CREATE TABLE `disaster_managementapp_guildline` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `Guildline` varchar(100) NOT NULL,
  `Date` date NOT NULL,
  `Time` varchar(100) NOT NULL,
  `Camp_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `disaster_managementA_Camp_id_964358eb_fk_disaster_` (`Camp_id`),
  CONSTRAINT `disaster_managementA_Camp_id_964358eb_fk_disaster_` FOREIGN KEY (`Camp_id`) REFERENCES `disaster_managementapp_camp` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `disaster_managementapp_guildline` */

insert  into `disaster_managementapp_guildline`(`id`,`Guildline`,`Date`,`Time`,`Camp_id`) values 
(1,'All coordinators should take proper care in their camp','2024-02-13','2024-02-13 10:02:44.966981',1);

/*Table structure for table `disaster_managementapp_location` */

DROP TABLE IF EXISTS `disaster_managementapp_location`;

CREATE TABLE `disaster_managementapp_location` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `Latitude` varchar(100) NOT NULL,
  `Longitude` varchar(100) NOT NULL,
  `LOGIN_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `disaster_managementA_LOGIN_id_4f7dc8f0_fk_disaster_` (`LOGIN_id`),
  CONSTRAINT `disaster_managementA_LOGIN_id_4f7dc8f0_fk_disaster_` FOREIGN KEY (`LOGIN_id`) REFERENCES `disaster_managementapp_login` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `disaster_managementapp_location` */

insert  into `disaster_managementapp_location`(`id`,`Latitude`,`Longitude`,`LOGIN_id`) values 
(1,'11.257745','75.784535',8);

/*Table structure for table `disaster_managementapp_login` */

DROP TABLE IF EXISTS `disaster_managementapp_login`;

CREATE TABLE `disaster_managementapp_login` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `Username` varchar(100) NOT NULL,
  `Password` varchar(100) NOT NULL,
  `Type` varchar(100) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=9 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `disaster_managementapp_login` */

insert  into `disaster_managementapp_login`(`id`,`Username`,`Password`,`Type`) values 
(1,'admin','123','admin'),
(2,'anagha','Anagha@123','camp coordinator'),
(3,'abhishek','Abhishek@123','camp coordinator'),
(4,'nasla','Nasla@123','volunteer'),
(5,'Sarga','Sarga@123','volunteer'),
(6,'sarga_sarga','NAAS@123','emergency_response'),
(7,'sarga','Sarga@123','user'),
(8,'anagha','anagha@123','user');

/*Table structure for table `disaster_managementapp_manage_goods` */

DROP TABLE IF EXISTS `disaster_managementapp_manage_goods`;

CREATE TABLE `disaster_managementapp_manage_goods` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `Status` varchar(100) NOT NULL,
  `Date` date NOT NULL,
  `Volunteer_id` bigint NOT NULL,
  `GOODS_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `disaster_managementA_Volunteer_id_265455c1_fk_disaster_` (`Volunteer_id`),
  KEY `disaster_managementA_GOODS_id_fd11e366_fk_disaster_` (`GOODS_id`),
  CONSTRAINT `disaster_managementA_GOODS_id_fd11e366_fk_disaster_` FOREIGN KEY (`GOODS_id`) REFERENCES `disaster_managementapp_goods` (`id`),
  CONSTRAINT `disaster_managementA_Volunteer_id_265455c1_fk_disaster_` FOREIGN KEY (`Volunteer_id`) REFERENCES `disaster_managementapp_volunteer` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `disaster_managementapp_manage_goods` */

/*Table structure for table `disaster_managementapp_medical_request` */

DROP TABLE IF EXISTS `disaster_managementapp_medical_request`;

CREATE TABLE `disaster_managementapp_medical_request` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `Request` varchar(100) NOT NULL,
  `Date` date NOT NULL,
  `Status` varchar(100) NOT NULL,
  `LOGIN_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `disaster_managementA_LOGIN_id_fb462c86_fk_disaster_` (`LOGIN_id`),
  CONSTRAINT `disaster_managementA_LOGIN_id_fb462c86_fk_disaster_` FOREIGN KEY (`LOGIN_id`) REFERENCES `disaster_managementapp_login` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `disaster_managementapp_medical_request` */

insert  into `disaster_managementapp_medical_request`(`id`,`Request`,`Date`,`Status`,`LOGIN_id`) values 
(1,'Need more sanitary pad','2024-02-13','pending',3),
(2,'Availability of emergency medicine','2024-02-09','pending',3);

/*Table structure for table `disaster_managementapp_medical_support` */

DROP TABLE IF EXISTS `disaster_managementapp_medical_support`;

CREATE TABLE `disaster_managementapp_medical_support` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `Medical_need` varchar(100) NOT NULL,
  `Details` varchar(100) NOT NULL,
  `Date` date NOT NULL,
  `Camp_coordinator_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `disaster_managementA_Camp_coordinator_id_d6860914_fk_disaster_` (`Camp_coordinator_id`),
  CONSTRAINT `disaster_managementA_Camp_coordinator_id_d6860914_fk_disaster_` FOREIGN KEY (`Camp_coordinator_id`) REFERENCES `disaster_managementapp_camp_coordinator` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `disaster_managementapp_medical_support` */

insert  into `disaster_managementapp_medical_support`(`id`,`Medical_need`,`Details`,`Date`,`Camp_coordinator_id`) values 
(1,'fever','cough and headache','2024-02-13',2),
(2,'stomach pain','severe pain','2024-02-13',2);

/*Table structure for table `disaster_managementapp_member` */

DROP TABLE IF EXISTS `disaster_managementapp_member`;

CREATE TABLE `disaster_managementapp_member` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `First_name` varchar(100) NOT NULL,
  `Last_name` varchar(100) NOT NULL,
  `Phone` bigint NOT NULL,
  `Age` varchar(100) NOT NULL,
  `Gender` varchar(100) NOT NULL,
  `Aadhar_id` varchar(100) NOT NULL,
  `Image` varchar(100) NOT NULL,
  `Camp_coordinator_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `disaster_managementA_Camp_coordinator_id_62378546_fk_disaster_` (`Camp_coordinator_id`),
  CONSTRAINT `disaster_managementA_Camp_coordinator_id_62378546_fk_disaster_` FOREIGN KEY (`Camp_coordinator_id`) REFERENCES `disaster_managementapp_camp_coordinator` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `disaster_managementapp_member` */

insert  into `disaster_managementapp_member`(`id`,`First_name`,`Last_name`,`Phone`,`Age`,`Gender`,`Aadhar_id`,`Image`,`Camp_coordinator_id`) values 
(1,'Vishnu','k',8891423704,'20','male','aadhar.png','1691826672144.jpg',2),
(2,'Adil','p',9446784513,'21','male','aadhar_nPiWSx6.png','1691826672144_peXDajm.jpg',2),
(3,'Manu','kk',9895496476,'20','male','aadhar_9gJ1g3H.png','1691826672144_Nttbom1.jpg',1);

/*Table structure for table `disaster_managementapp_needs` */

DROP TABLE IF EXISTS `disaster_managementapp_needs`;

CREATE TABLE `disaster_managementapp_needs` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `Product_id` bigint NOT NULL,
  `Quantity` varchar(100) NOT NULL,
  `Date` date NOT NULL,
  `Status` varchar(100) NOT NULL,
  `Camp_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `disaster_managementApp_needs_Product_id_f937e5fd` (`Product_id`),
  KEY `disaster_managementA_Camp_id_78027efe_fk_disaster_` (`Camp_id`),
  CONSTRAINT `disaster_managementA_Camp_id_78027efe_fk_disaster_` FOREIGN KEY (`Camp_id`) REFERENCES `disaster_managementapp_camp` (`id`),
  CONSTRAINT `disaster_managementA_Product_id_f937e5fd_fk_disaster_` FOREIGN KEY (`Product_id`) REFERENCES `disaster_managementapp_stock` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `disaster_managementapp_needs` */

insert  into `disaster_managementapp_needs`(`id`,`Product_id`,`Quantity`,`Date`,`Status`,`Camp_id`) values 
(1,1,'23','2024-02-13','pending',2),
(2,2,'12','2024-02-13','pending',2),
(3,3,'20','2024-02-13','pending',2),
(4,4,'20','2024-02-13','pending',1);

/*Table structure for table `disaster_managementapp_notification` */

DROP TABLE IF EXISTS `disaster_managementapp_notification`;

CREATE TABLE `disaster_managementapp_notification` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `Notification` varchar(100) NOT NULL,
  `Date` date NOT NULL,
  `Time` date NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `disaster_managementapp_notification` */

insert  into `disaster_managementapp_notification`(`id`,`Notification`,`Date`,`Time`) values 
(1,'volunteers report at coordinators','2024-02-13','2024-02-13');

/*Table structure for table `disaster_managementapp_public` */

DROP TABLE IF EXISTS `disaster_managementapp_public`;

CREATE TABLE `disaster_managementapp_public` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `First_name` varchar(100) NOT NULL,
  `Last_name` varchar(100) NOT NULL,
  `Phone` bigint NOT NULL,
  `Age` varchar(100) NOT NULL,
  `Gender` varchar(100) NOT NULL,
  `Email` varchar(100) NOT NULL,
  `Place` varchar(100) NOT NULL,
  `Post` varchar(100) NOT NULL,
  `Pin` varchar(100) NOT NULL,
  `LOGIN_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `disaster_managementA_LOGIN_id_653a4bad_fk_disaster_` (`LOGIN_id`),
  CONSTRAINT `disaster_managementA_LOGIN_id_653a4bad_fk_disaster_` FOREIGN KEY (`LOGIN_id`) REFERENCES `disaster_managementapp_login` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `disaster_managementapp_public` */

insert  into `disaster_managementapp_public`(`id`,`First_name`,`Last_name`,`Phone`,`Age`,`Gender`,`Email`,`Place`,`Post`,`Pin`,`LOGIN_id`) values 
(1,'Sarga','Ajith',918891423704,'19','Male','','palazhi','palazhi','673014',7),
(2,'anagha ','p',7306062742,'20','Male','','malaparamb','vellimadukkunu','673009',8);

/*Table structure for table `disaster_managementapp_services` */

DROP TABLE IF EXISTS `disaster_managementapp_services`;

CREATE TABLE `disaster_managementapp_services` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `Service` varchar(100) NOT NULL,
  `Status` varchar(100) NOT NULL,
  `Volunteer_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `disaster_managementA_Volunteer_id_220514ae_fk_disaster_` (`Volunteer_id`),
  CONSTRAINT `disaster_managementA_Volunteer_id_220514ae_fk_disaster_` FOREIGN KEY (`Volunteer_id`) REFERENCES `disaster_managementapp_volunteer` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `disaster_managementapp_services` */

insert  into `disaster_managementapp_services`(`id`,`Service`,`Status`,`Volunteer_id`) values 
(1,'Toilets are unhygienic','pending',1),
(2,'Electronic devices are not properely working','pending',1),
(3,'Roofs are leaking','pending',2);

/*Table structure for table `disaster_managementapp_stock` */

DROP TABLE IF EXISTS `disaster_managementapp_stock`;

CREATE TABLE `disaster_managementapp_stock` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `Category` varchar(100) NOT NULL,
  `Product_name` varchar(100) NOT NULL,
  `Quantity` varchar(100) NOT NULL,
  `Image` varchar(100) NOT NULL,
  `Camp_coordinator_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `disaster_managementA_Camp_coordinator_id_19d126ca_fk_disaster_` (`Camp_coordinator_id`),
  CONSTRAINT `disaster_managementA_Camp_coordinator_id_19d126ca_fk_disaster_` FOREIGN KEY (`Camp_coordinator_id`) REFERENCES `disaster_managementapp_camp_coordinator` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `disaster_managementapp_stock` */

insert  into `disaster_managementapp_stock`(`id`,`Category`,`Product_name`,`Quantity`,`Image`,`Camp_coordinator_id`) values 
(1,'Food','Bread','15','pexels-elviss-railijs-bitāns-1448665.jpg',1),
(2,'Medicine','Tablets','12','pexels-anna-shvets-3683080.jpg',2),
(3,'Water','Mineral water','20','pexels-steve-johnson-1000084.jpg',1),
(4,'Medicine','Tablet','22','pexels-anna-shvets-3683080_1KkGiVc.jpg',1);

/*Table structure for table `disaster_managementapp_volunteer` */

DROP TABLE IF EXISTS `disaster_managementapp_volunteer`;

CREATE TABLE `disaster_managementapp_volunteer` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `Name` varchar(100) NOT NULL,
  `Phone` bigint NOT NULL,
  `Email` varchar(100) NOT NULL,
  `Gender` varchar(100) NOT NULL,
  `Address` varchar(100) NOT NULL,
  `Place` varchar(100) NOT NULL,
  `Post` varchar(100) NOT NULL,
  `Pin` varchar(100) NOT NULL,
  `LOGIN_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `disaster_managementA_LOGIN_id_d4cfb2ca_fk_disaster_` (`LOGIN_id`),
  CONSTRAINT `disaster_managementA_LOGIN_id_d4cfb2ca_fk_disaster_` FOREIGN KEY (`LOGIN_id`) REFERENCES `disaster_managementapp_login` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `disaster_managementapp_volunteer` */

insert  into `disaster_managementapp_volunteer`(`id`,`Name`,`Phone`,`Email`,`Gender`,`Address`,`Place`,`Post`,`Pin`,`LOGIN_id`) values 
(1,'nasla',9895496476,'nasla@gmail.com','F','Kousthubam House ulladamveetile kumaraswamy chelanur po  Kozhikode','naduvattam','naduvattam','673003',4),
(2,'Sarga',8891423704,'sarga@gmail.com','F','sreenilayam moyazhithazham palazhi','palazhi','athani','673014',5);

/*Table structure for table `django_admin_log` */

DROP TABLE IF EXISTS `django_admin_log`;

CREATE TABLE `django_admin_log` (
  `id` int NOT NULL AUTO_INCREMENT,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext,
  `object_repr` varchar(200) NOT NULL,
  `action_flag` smallint unsigned NOT NULL,
  `change_message` longtext NOT NULL,
  `content_type_id` int DEFAULT NULL,
  `user_id` int NOT NULL,
  PRIMARY KEY (`id`),
  KEY `django_admin_log_content_type_id_c4bce8eb_fk_django_co` (`content_type_id`),
  KEY `django_admin_log_user_id_c564eba6_fk_auth_user_id` (`user_id`),
  CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`),
  CONSTRAINT `django_admin_log_user_id_c564eba6_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`),
  CONSTRAINT `django_admin_log_chk_1` CHECK ((`action_flag` >= 0))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `django_admin_log` */

/*Table structure for table `django_content_type` */

DROP TABLE IF EXISTS `django_content_type`;

CREATE TABLE `django_content_type` (
  `id` int NOT NULL AUTO_INCREMENT,
  `app_label` varchar(100) NOT NULL,
  `model` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `django_content_type` */

/*Table structure for table `django_migrations` */

DROP TABLE IF EXISTS `django_migrations`;

CREATE TABLE `django_migrations` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `app` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `applied` datetime(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `django_migrations` */

/*Table structure for table `django_session` */

DROP TABLE IF EXISTS `django_session`;

CREATE TABLE `django_session` (
  `session_key` varchar(40) NOT NULL,
  `session_data` longtext NOT NULL,
  `expire_date` datetime(6) NOT NULL,
  PRIMARY KEY (`session_key`),
  KEY `django_session_expire_date_a5c62663` (`expire_date`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `django_session` */

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;
