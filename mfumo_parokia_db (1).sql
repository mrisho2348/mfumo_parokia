-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Aug 29, 2026 at 10:53 PM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `mfumo_parokia_db`
--

-- --------------------------------------------------------

--
-- Table structure for table `auth_group`
--

CREATE TABLE `auth_group` (
  `id` int(11) NOT NULL,
  `name` varchar(150) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `auth_group_permissions`
--

CREATE TABLE `auth_group_permissions` (
  `id` bigint(20) NOT NULL,
  `group_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `auth_permission`
--

CREATE TABLE `auth_permission` (
  `id` int(11) NOT NULL,
  `name` varchar(255) NOT NULL,
  `content_type_id` int(11) NOT NULL,
  `codename` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `auth_permission`
--

INSERT INTO `auth_permission` (`id`, `name`, `content_type_id`, `codename`) VALUES
(1, 'Can add log entry', 1, 'add_logentry'),
(2, 'Can change log entry', 1, 'change_logentry'),
(3, 'Can delete log entry', 1, 'delete_logentry'),
(4, 'Can view log entry', 1, 'view_logentry'),
(5, 'Can add permission', 3, 'add_permission'),
(6, 'Can change permission', 3, 'change_permission'),
(7, 'Can delete permission', 3, 'delete_permission'),
(8, 'Can view permission', 3, 'view_permission'),
(9, 'Can add group', 2, 'add_group'),
(10, 'Can change group', 2, 'change_group'),
(11, 'Can delete group', 2, 'delete_group'),
(12, 'Can view group', 2, 'view_group'),
(13, 'Can add content type', 4, 'add_contenttype'),
(14, 'Can change content type', 4, 'change_contenttype'),
(15, 'Can delete content type', 4, 'delete_contenttype'),
(16, 'Can view content type', 4, 'view_contenttype'),
(17, 'Can add session', 5, 'add_session'),
(18, 'Can change session', 5, 'change_session'),
(19, 'Can delete session', 5, 'delete_session'),
(20, 'Can view session', 5, 'view_session'),
(21, 'Can add Community', 6, 'add_community'),
(22, 'Can change Community', 6, 'change_community'),
(23, 'Can delete Community', 6, 'delete_community'),
(24, 'Can view Community', 6, 'view_community'),
(25, 'Can add Zone', 9, 'add_zone'),
(26, 'Can change Zone', 9, 'change_zone'),
(27, 'Can delete Zone', 9, 'delete_zone'),
(28, 'Can view Zone', 9, 'view_zone'),
(29, 'Can add Household', 7, 'add_household'),
(30, 'Can change Household', 7, 'change_household'),
(31, 'Can delete Household', 7, 'delete_household'),
(32, 'Can view Household', 7, 'view_household'),
(33, 'Can add Member', 8, 'add_member'),
(34, 'Can change Member', 8, 'change_member'),
(35, 'Can delete Member', 8, 'delete_member'),
(36, 'Can view Member', 8, 'view_member'),
(37, 'Can add Asset Category', 10, 'add_assetcategory'),
(38, 'Can change Asset Category', 10, 'change_assetcategory'),
(39, 'Can delete Asset Category', 10, 'delete_assetcategory'),
(40, 'Can view Asset Category', 10, 'view_assetcategory'),
(41, 'Can add Asset Item', 11, 'add_assetitem'),
(42, 'Can change Asset Item', 11, 'change_assetitem'),
(43, 'Can delete Asset Item', 11, 'delete_assetitem'),
(44, 'Can view Asset Item', 11, 'view_assetitem'),
(45, 'Can add financial year', 14, 'add_financialyear'),
(46, 'Can change financial year', 14, 'change_financialyear'),
(47, 'Can delete financial year', 14, 'delete_financialyear'),
(48, 'Can view financial year', 14, 'view_financialyear'),
(49, 'Can add contribution', 13, 'add_contribution'),
(50, 'Can change contribution', 13, 'change_contribution'),
(51, 'Can delete contribution', 13, 'delete_contribution'),
(52, 'Can view contribution', 13, 'view_contribution'),
(53, 'Can add budget head', 12, 'add_budgethead'),
(54, 'Can change budget head', 12, 'change_budgethead'),
(55, 'Can delete budget head', 12, 'delete_budgethead'),
(56, 'Can view budget head', 12, 'view_budgethead'),
(57, 'Can add Sacrament', 15, 'add_sacrament'),
(58, 'Can change Sacrament', 15, 'change_sacrament'),
(59, 'Can delete Sacrament', 15, 'delete_sacrament'),
(60, 'Can view Sacrament', 15, 'view_sacrament'),
(61, 'Can add Event', 16, 'add_event'),
(62, 'Can change Event', 16, 'change_event'),
(63, 'Can delete Event', 16, 'delete_event'),
(64, 'Can view Event', 16, 'view_event'),
(65, 'Can add User', 18, 'add_customuser'),
(66, 'Can change User', 18, 'change_customuser'),
(67, 'Can delete User', 18, 'delete_customuser'),
(68, 'Can view User', 18, 'view_customuser'),
(69, 'Can add Administrator', 17, 'add_adminhod'),
(70, 'Can change Administrator', 17, 'change_adminhod'),
(71, 'Can delete Administrator', 17, 'delete_adminhod'),
(72, 'Can view Administrator', 17, 'view_adminhod'),
(73, 'Can add Staff', 19, 'add_staff'),
(74, 'Can change Staff', 19, 'change_staff'),
(75, 'Can delete Staff', 19, 'delete_staff'),
(76, 'Can view Staff', 19, 'view_staff'),
(77, 'Can add Attendance Record', 20, 'add_attendance'),
(78, 'Can change Attendance Record', 20, 'change_attendance'),
(79, 'Can delete Attendance Record', 20, 'delete_attendance'),
(80, 'Can view Attendance Record', 20, 'view_attendance'),
(81, 'Can add cash category', 22, 'add_cashcategory'),
(82, 'Can change cash category', 22, 'change_cashcategory'),
(83, 'Can delete cash category', 22, 'delete_cashcategory'),
(84, 'Can view cash category', 22, 'view_cashcategory'),
(85, 'Can add cashbook entry', 21, 'add_cashbookentry'),
(86, 'Can change cashbook entry', 21, 'change_cashbookentry'),
(87, 'Can delete cashbook entry', 21, 'delete_cashbookentry'),
(88, 'Can view cashbook entry', 21, 'view_cashbookentry'),
(89, 'Can add Baptism Levy Rate', 23, 'add_baptismlevyrate'),
(90, 'Can change Baptism Levy Rate', 23, 'change_baptismlevyrate'),
(91, 'Can delete Baptism Levy Rate', 23, 'delete_baptismlevyrate'),
(92, 'Can view Baptism Levy Rate', 23, 'view_baptismlevyrate'),
(93, 'Can add household pledge', 25, 'add_householdpledge'),
(94, 'Can change household pledge', 25, 'change_householdpledge'),
(95, 'Can delete household pledge', 25, 'delete_householdpledge'),
(96, 'Can view household pledge', 25, 'view_householdpledge'),
(97, 'Can add collection batch', 24, 'add_collectionbatch'),
(98, 'Can change collection batch', 24, 'change_collectionbatch'),
(99, 'Can delete collection batch', 24, 'delete_collectionbatch'),
(100, 'Can view collection batch', 24, 'view_collectionbatch'),
(101, 'Can add Receipt Sequence', 26, 'add_receiptsequence'),
(102, 'Can change Receipt Sequence', 26, 'change_receiptsequence'),
(103, 'Can delete Receipt Sequence', 26, 'delete_receiptsequence'),
(104, 'Can view Receipt Sequence', 26, 'view_receiptsequence');

-- --------------------------------------------------------

--
-- Table structure for table `django_admin_log`
--

CREATE TABLE `django_admin_log` (
  `id` int(11) NOT NULL,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext DEFAULT NULL,
  `object_repr` varchar(200) NOT NULL,
  `action_flag` smallint(5) UNSIGNED NOT NULL,
  `change_message` longtext NOT NULL,
  `content_type_id` int(11) DEFAULT NULL,
  `user_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `django_content_type`
--

CREATE TABLE `django_content_type` (
  `id` int(11) NOT NULL,
  `app_label` varchar(100) NOT NULL,
  `model` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `django_content_type`
--

INSERT INTO `django_content_type` (`id`, `app_label`, `model`) VALUES
(1, 'admin', 'logentry'),
(2, 'auth', 'group'),
(3, 'auth', 'permission'),
(4, 'contenttypes', 'contenttype'),
(23, 'fedha', 'baptismlevyrate'),
(12, 'fedha', 'budgethead'),
(21, 'fedha', 'cashbookentry'),
(22, 'fedha', 'cashcategory'),
(24, 'fedha', 'collectionbatch'),
(13, 'fedha', 'contribution'),
(14, 'fedha', 'financialyear'),
(25, 'fedha', 'householdpledge'),
(26, 'fedha', 'receiptsequence'),
(15, 'liturujia', 'sacrament'),
(10, 'mali', 'assetcategory'),
(11, 'mali', 'assetitem'),
(16, 'matukio', 'event'),
(5, 'sessions', 'session'),
(17, 'wafanyakazi', 'adminhod'),
(18, 'wafanyakazi', 'customuser'),
(19, 'wafanyakazi', 'staff'),
(20, 'wanajumuiya', 'attendance'),
(6, 'wanajumuiya', 'community'),
(7, 'wanajumuiya', 'household'),
(8, 'wanajumuiya', 'member'),
(9, 'wanajumuiya', 'zone');

-- --------------------------------------------------------

--
-- Table structure for table `django_migrations`
--

CREATE TABLE `django_migrations` (
  `id` bigint(20) NOT NULL,
  `app` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `applied` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `django_migrations`
--

INSERT INTO `django_migrations` (`id`, `app`, `name`, `applied`) VALUES
(1, 'contenttypes', '0001_initial', '2026-06-09 20:17:01.000000'),
(2, 'contenttypes', '0002_remove_content_type_name', '2026-06-09 20:17:02.000000'),
(3, 'auth', '0001_initial', '2026-06-09 20:17:08.000000'),
(4, 'auth', '0002_alter_permission_name_max_length', '2026-06-09 20:17:10.000000'),
(5, 'auth', '0003_alter_user_email_max_length', '2026-06-09 20:17:10.000000'),
(6, 'auth', '0004_alter_user_username_opts', '2026-06-09 20:17:10.000000'),
(7, 'auth', '0005_alter_user_last_login_null', '2026-06-09 20:17:10.000000'),
(8, 'auth', '0006_require_contenttypes_0002', '2026-06-09 20:17:10.000000'),
(9, 'auth', '0007_alter_validators_add_error_messages', '2026-06-09 20:17:10.000000'),
(10, 'auth', '0008_alter_user_username_max_length', '2026-06-09 20:17:10.000000'),
(11, 'auth', '0009_alter_user_last_name_max_length', '2026-06-09 20:17:10.000000'),
(12, 'auth', '0010_alter_group_name_max_length', '2026-06-09 20:17:10.000000'),
(13, 'auth', '0011_update_proxy_permissions', '2026-06-09 20:17:10.000000'),
(14, 'auth', '0012_alter_user_first_name_max_length', '2026-06-09 20:17:10.000000'),
(15, 'wafanyakazi', '0001_initial', '2026-06-09 20:17:19.000000'),
(16, 'admin', '0001_initial', '2026-06-09 20:17:22.000000'),
(17, 'admin', '0002_logentry_remove_auto_add', '2026-06-09 20:17:22.000000'),
(18, 'admin', '0003_logentry_add_action_flag_choices', '2026-06-09 20:17:22.000000'),
(19, 'wanajumuiya', '0001_initial', '2026-06-09 20:17:27.000000'),
(20, 'fedha', '0001_initial', '2026-06-09 20:17:31.000000'),
(21, 'liturujia', '0001_initial', '2026-06-09 20:17:34.000000'),
(22, 'mali', '0001_initial', '2026-06-09 20:17:36.000000'),
(23, 'matukio', '0001_initial', '2026-06-09 20:17:36.000000'),
(24, 'sessions', '0001_initial', '2026-06-09 20:17:37.000000'),
(25, 'fedha', '0002_alter_contribution_date', '2026-06-11 12:07:57.000000'),
(26, 'wafanyakazi', '0002_remove_staff_full_name_staff_middle_name', '2026-06-11 13:35:46.000000'),
(27, 'fedha', '0003_remove_budgethead_actual_amount_and_more', '2026-08-20 21:08:53.000000'),
(28, 'wanajumuiya', '0002_member_age_member_card_number_attendance', '2026-08-20 21:08:55.000000'),
(29, 'fedha', '0004_alter_contribution_contribution_type_baptismlevyrate', '2026-08-25 09:46:37.000000'),
(30, 'wafanyakazi', '0003_alter_customuser_user_type', '2026-08-25 20:50:42.000000'),
(31, 'wanajumuiya', '0003_community_leader_member_user', '2026-08-25 20:50:48.000000'),
(32, 'fedha', '0005_collectionbatch_householdpledge_and_batch', '2026-08-27 23:34:26.000000'),
(33, 'fedha', '0006_receiptsequence', '2026-08-29 10:53:13.000000');

-- --------------------------------------------------------

--
-- Table structure for table `django_session`
--

CREATE TABLE `django_session` (
  `session_key` varchar(40) NOT NULL,
  `session_data` longtext NOT NULL,
  `expire_date` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `django_session`
--

INSERT INTO `django_session` (`session_key`, `session_data`, `expire_date`) VALUES
('0i2bsh9v2d6n4h5ma6wh6ik8p9wtjx7j', '.eJxVjsEOgjAQBf9lr0qzW6TQHr17806221ZQAgkUE2P8d0PCQa9vJpP3hpbX3LXrEue2D-BAExx_R8_yiONGwp3H26RkGvPce7UpaqeLukwhDufd_Qt0vHTgoJSQjBVfmSheJCRBE5OUhirb4KnWdUiWg3gTKPpEyDY1yJ4MNZX1Go4w8JJbltw_-_zarqI2BTaFtle0DmtXkiIqieoDokOEzxcplUY4:1x0F2B:OILlSx4egIl7RJkf_HGW7ApPH3BpHqwyChyNpEg3va8', '2026-08-29 10:07:31.000000'),
('0v1f7wollcra48y5so3t16gkmtxinygk', '.eJxVjMEOgjAQBf9lr0Kz3UJbevTuzTvZ0lZQAgkUE2P8d0PCQa9vZt4bWt5y325rXNohgAMFxe_muXvEaQfhztNtFt085WXwYlfEQVdxmUMcz4f7d9Dz2u-1VNYkosYn1QQtk61ZJt9pDqHyHL2iOtVEPkmLSTZBGWq0NNEbqjhqKGDkNbfc5eE55Bc4ICRdoi2pupJ0UjvUwmg0aE-IDhE-X5x8RR0:1wyc1W:CZXBem-H8ivrFhcV3v8TxzWDKNWsOVjxSaTrtv0Hq-0', '2026-08-24 22:16:06.000000'),
('1qnxg1z551ad8xwuf5xq7tt1jqyr5q3p', '.eJxVjLEOgyAURf_lrVUCD0Fg7N6tu3kIVFujiWCTpum_NyYO7XrPOfcNHW1l6LYc124M4EBC9bt56h9x3kG403xbWL_MZR092xV20MwuS4jT-XD_DgbKw14LadqEaH2SNmiRjCKRfK8phMZT9BJVUog-CcOTsEG2aLVoo2-xoaihgoly6agv43MsL3CAHHXNTY38KqwTyinDGiOxMSfOHefw-QKdGEUn:1wx8F4:mIeAUe6LFY467AS4PwZeOikADM2h7HqgBB0teGircO4', '2026-08-20 20:15:58.000000'),
('38hzjj9wfrv7oego5hpjrnfwr0xls70u', '.eJxVjDsOwjAQBe-yLWDtrhP_Sno6-mgd2ySAEokYJIS4O4pEAe2bmfeCTu516O5LvnVjggAatr9blP6SpxWks0ynWfXzVG9jVKuivnRRhznl6_7r_h0MsgxrTdrZwuxj0T4ZKq4VKrE3klITJUfNbWmZYyGHhXzSlr0hm6PlRrKBLVxlqZ30dXyM9QkBGNns0O24PRIFbQJ65RpL6DaIARHeH5zcRSI:1wypRp:PvYI2jbibjU0Udk3nZurpzquka6kdpldnICq-_DiKgo', '2026-08-25 12:36:09.000000'),
('3whmdwg1iqfk5yr6301uv98vmlbz9elo', 'eyJsYW5ndWFnZSI6InN3In0:1wYuno:D4gN9TUebW1uT3hqWE9gMRTnP3YQi51ULyFXeAL8jP0', '2026-06-15 01:03:44.000000'),
('3yhxgltwn5pxw30kap0jx11r8d8ir5s5', '.eJxVjMEOwiAQBf9lryqBXYHC0bs3781SwFabNinUxBj_3TTxoNc3M-8FLa-1b9eSlnaI4IFg_7sF7u5p2kC88XSdRTdPdRmC2BTxpUWc55jG09f9O-i59FutqLEZ0YVMLhqVG80qh85wjMfAKRDqrBFDVo3MykWy6IyyKVg8cjKwh5FLbbmrw2OoT_CAEs1BNgfUF2U9oScnNJGWuJPSSwnvD5zWRR0:1wyv0q:FH4zeYqIqJvnFYCjUZd0nhAgt0AQMspcxlfKFbRzhYQ', '2026-08-25 18:32:40.000000'),
('40xovm9ugs8f6i7i2j3hfejbesi58mt5', 'eyJsYW5ndWFnZSI6InN3In0:1wY4lJ:nLSNzlrH7AKT6Ym66BNRhPDl3Dy6lLR49HJrzEAxo-Y', '2026-06-12 17:29:41.000000'),
('44vu8l2twpggqxnzvoz71krlcgq93t66', '.eJxVjDsOwjAQBe_iGll4Hf8o6TmDtZv1kgBypDipEHdHllJA-2bmvVXGfZvy3sqaZ1YXZdXpdyMcn6V2wA-s90WPS93WmXRX9EGbvi1cXtfD_TuYsE29NjYGAUgkNrE3Eh0aodEj80BYyIITB0Bi4llMYhsgeRMKBRiwePX5AvaSODY:1wxJwP:wb1yuyzxvjEoZiSJQZUufzNUqt4WR3XJEe03uWbn5Y0', '2026-08-21 08:45:29.000000'),
('4s6ckcf0yludw03cpswcqzaol5k98cam', '.eJxVjMEOgjAQBf9lr0Kz3UJbevTuzTvZ0lZQAgkUE2P8d0PCQa9vZt4bWt5y325rXNohgAMFxe_muXvEaQfhztNtFt085WXwYlfEQVdxmUMcz4f7d9Dz2u-1VNYkosYn1QQtk61ZJt9pDqHyHL2iOtVEPkmLSTZBGWq0NNEbqjhqKGDkNbfc5eE55Bc4ICRdoi1JXqVyWDu0AitlNJ4QHSJ8vpvbRRM:1wxOvk:5Qf1Q7pQcl-x3ZaUKrrTU4rIn6vNJvszD_mp1LFv-VQ', '2026-08-21 14:05:08.000000'),
('517tg8pykjlb2bktqodeh34ktsmfzbdz', '.eJxVjDsOwjAQBe-yLWCt15_ELunp6KN1bJNAlEixQUKIu6NIFNC-mXkv6Pheh-5e0tqNETwo2P9ugftbmjcQrzxfFtEvc13HIDZFfGkRpyWm6fh1_w4GLsNWS9U2mciFrFy0MreGZQ695Rh14BQUmWyIQpYtZumiashZ2aTQkOZkYQ8Tl9pxX8fHWJ_ggZDsAdsD4RmN185rJ7QxCt0O0SPC-wOdDUUm:1wwvew:abgbJsDK7YUEV1FfI486qvWVP9NhxtqBxfSr8zFDl3k', '2026-08-20 06:49:50.000000'),
('5c5ctg8pjofe81vluz7usasqdfuvluea', '.eJxVjssOgjAQRf9ltkozBfqgS_fu3JNpO0qVQEKLiTH-uyFhodt7Tk7uG3pay9CvmZc-RXAg4fi7eQoPnjYQ7zTdZhHmqSzJi00RO83iPEceT7v7FxgoD-CAo1dNp5VWwQSFJHWUgbCxbLxnjIaZmVryxkbl2V5NTRE7xayM1X57NVIuPYWSnqm8wEGNta5QVxIv0jiUrpFCo5atPSA6RPh8AdJpRdM:1wXMJ1:jM7DzWeT85EN8hSUYoUqzlVtlUyCOgIA5g1_TgjokEY', '2026-06-10 18:01:31.000000'),
('5piou8qcba0mao2sg4d2zwolatgwhblo', 'eyJsYW5ndWFnZSI6InN3In0:1wZ5hh:6jMcOZh8SDt8NY4LLC6Eczn_gwKjHqGg_EgJM81DIFg', '2026-06-15 12:42:09.000000'),
('5u91skbmmzbrjtxhnp6ad4msvd95c64e', '.eJxVjssOgjAQRf9ltkozbemDLt27c0-m7SgogQSKiTH-uyFhodt7Tk7uG1paS9euC89tnyGAhOPvFik9eNxAvtN4m0SaxjL3UWyK2OkizlPm4bS7f4GOlg4CcI5GN9ZYk1wySNJmmQi1ZxcjY3bMzFRTdD6byP7qFGVsDLNx3sbt1UBLaSmV_tmXFwRQqGyFtpLqInVQOkglpFe1dgfEgAifL9J_RdQ:1wY1qq:9LQcYx_XY0eT6WB3j7jK21TEsHzy8UWL_Ihs8Uy4EWk', '2026-06-12 14:23:12.000000'),
('5w54znm7ei58v2b9vnoqa20yquii1bzo', 'eyJsYW5ndWFnZSI6InN3In0:1wZ5hk:_KmABYtW8awQ-ReKa3OtVi8e1dG6NMGA3t2dqz67HIA', '2026-06-15 12:42:12.000000'),
('6hd0zexj0bnwsjgk1d611pq9vw0v16su', '.eJxVjMEOgjAQBf9lr0LT3dJCe_TuzTvZ0lZQAgkUE2P8d0PCQa9vZt4bWt5y325rXNohgAMFxe_muXvEaQfhztNtFt085WXwYlfEQVdxmUMcz4f7d9Dz2u81qqZORNYnZYPB1GjG5DvDIVSeo1ekkybyCRuZ0AZVkzVYR19TxdFAASOvueUuD88hv8ABSTKlbEq0V0RXkUMltNSI1UlKJyV8vpwPRRE:1wwegP:o4LI0YpRQCKDyv8pn_O2FEiEdPCfgKKH7fMLoeAwWng', '2026-08-19 12:42:13.000000'),
('6mcqy171xlapj15xrzcr2xcrrokw7roz', '.eJxVjL0OgjAURt_lrkLT3pa2dHR3cye3f4ISSKCYGOO7GxIGXb9zzveGjrbSd9ualm6I4EBC9bt5Co807SDeabrNLMxTWQbPdoUddGWXOabxfLh_Bz2t_V4LaU1GbH2WbdQi24ZE9kFTjMpT8hKb3CD6LCzPoo3SYKuFSd6goqShgpHW0lEow3MoL3CAHHXNbY38isIp4ZRh2mil1Ilzxzl8vpxzRR8:1wxAWB:LI3AdTmyh_RxwhVG1dO00hGtHHyh20vcLdXxfTOYHTU', '2026-08-20 22:41:47.000000'),
('7c4631u7gwwgdjv1aywsdq2jqbipav1n', '.eJxVjsEOgjAQBf9lr0qzW2gLPXr35p1s21VQAgkUE2P8d0PCQa9vJpP3hpbX3LXrInPbJ_BAcPzdAseHjBtIdx5vk4rTmOc-qE1RO13UeUoynHb3L9Dx0oEHScGUjTXWRBcNMtlEkbGsxYUgmJyICFccXJ1MkPrqNCdsjIhxtQ3bq4GX3HLM_bPPL_CgUdsCbUF0IevJedKq0aap6IDoEeHzBdMxRd4:1wXi5g:EgNuWYmih00o3CO1XKZkEUN0TcMG7Adryo9WHi1-mNU', '2026-06-11 17:17:12.000000'),
('7ooddryvhst3sv5nc7rxmo29th5al0au', '.eJxVjLEKwjAQQP_lVjVcksuZZnR3cy-XNLHV0oKNgoj_LgUHXd97vBe0cq99e1_yrR06CKA9bH9hlHTN02q6i0znWaV5qrchqjVRX7uo49zl8fBt_wa9LD0EMORZ2GEiibmwK2xJuCPLuVCyOWvWjgpHXUpujPXGicRGU4Oe2e9hC6MstZVUh8dQn-sSDe_Q78z-ZGwgHZxVaNgTbxADIrw_l-dEpQ:1wzjjF:AG8kq7ytKItsCf327zv-Yz11-obdN6A_cX6_y5ascsQ', '2026-08-28 00:41:53.000000'),
('8kra0t3gwc0sxk7u89betoqokymg1bfd', '.eJxVjMEOgjAQBf9lr0Kz3UJLe_TuzTvZ0lZQAgkUE2P8d0PCQa9vZt4bWt5y325rXNohgAMFxe_muXvEaQfhztNtFt085WXwYlfEQVdxmUMcz4f7d9Dz2u-1VI1JRNYnZYOWqalZJt9pDqHyHL2iOtVEPskGk7RBGbJamugNVRw1FDDymlvu8vAc8gscEJIusSmlvRI6pVxVCU3WKDwhOkT4fAGc3EUg:1wwmym:puKIWeTMtawEnbZ_bmOiu8CjxSZKMqHbjnQUWmFGtwY', '2026-08-19 21:33:44.000000'),
('8kxb51qj9uzr5cxz3cer4y2k4ai2h2gv', '.eJxVjMsKwjAQAP9lr9qwSfNoc_TuzXvZZFdbLS3YKIj471LoQa8zw7yho0fpu8ci925giKBb2P_CRPkm02r4StNlVnmeyn1Iak3UZhd1nFnGw9b-DXpaeohgdHDkvAS0pJkb44NtmevM2YWU0ZpaUrLnWsg5qcV6cUwtBzbhnLWHPYy0lI5yGZ5Dea1LNL7CpjLhZHR0JtpWaWxs43eIERE-X8c4RYs:1wzi1h:i7R8NLQZ-tJet47wN-O4nekHYpOnz2W9HruxPM0jA7Y', '2026-08-27 22:52:49.000000'),
('a5namp13n3nekh61zs4jw057bby2r1zl', '.eJxVjMEOgjAQBf9lr0LT3dIWevTuzTvZ0lZQAgkUE2P8d0PCQa9vZt4bWt5y325rXNohgAMFxe_muXvEaQfhztNtFt085WXwYlfEQVdxmUMcz4f7d9Dz2u81qtomosYn1QSDqdaMyXeGQ6g8R69IJ03kE9YyYROUpcagjd5SxdFAASOvueUuD88hv8ABSTKlNCXiFa1D45QSGklWdJLSSQmfL5uvRQ4:1wXj17:zWg5Vs36XiQ25niwZ11u5C1Mv_2vxXQPFK41YHCkbwI', '2026-06-11 18:16:33.000000'),
('avhmpk6wf2pq1uk4tl585k69s5ponpz7', '.eJxVjssOgjAQRf9ltkozFPqgS_fu3DfTdpQqgQSKiTH-uyFhodt7Tk7uGzytpffrwrPPCRzUcPzdAsUHjxtIdxpvk4jTWOYcxKaInS7iPCUeTrv7F-hp6cEBp6CaTiutookKqdapjoSNZRMCYzLMzNRSMDapwPZqJCXsFLMyVoft1UBL8RRLfubyAgcSpa5QV9hdpHTYOmyFlK1UeEB0iPD5AtKmRdA:1wX4YG:NfitM_n-IW4r_UIxnJ8oDR9IzdB3JdxAU0jzsZ1lYPY', '2026-06-09 23:04:04.000000'),
('b63zualz83tcw6xfleizbeialpxjptiq', '.eJxVjDsOgkAUAO_yarNZ9gdLae8ZyPshqFkSFirj3Q0JhbYzk3nDgPs2DXvVdZgFeshw-WWE_NRyCHlguS-Gl7KtM5kjMaet5raIvq5n-zeYsE7QQ4jsMsvos8QQiayO0npLbUoNaxd8bCymnLXtskeOiVAbJzERM7oU4PMF7Eo4Dg:1wyypf:r__CFUSFqPHW2dPmzzuT6aWxURw9CyI3wRIYcgo8uN4', '2026-08-25 22:37:23.000000'),
('be4a0wij3vcrlvzoanxlwz4rnhwf9rrs', '.eJxVjssKwjAQRf8lW22YTPOoWbp35z7kMbHV0kKTCiL-uxS60O09h8N9M-fX2ru10OKGxCzDjh1_x-Djg6aNpLufbjOP81SXIfBN4Tst_DInGs-7-xfofemZZVl4yCZGQNQmJ036FLOUpAwG2UoyWSORkiTUqQMZILUqK0zCJBVRbNHRl-p8rMNzqK_tKqBuoGvQXBFtqy0AF6YzEg4AFoB9vrFlRPQ:1wzihU:KPAoR_DpPp5-tFVjYQU-4CQfobbzXjc-kmMR7OO09sw', '2026-08-27 23:36:00.000000'),
('c41vtvssb56dsqxsm2tmofvli8459qlc', '.eJxVjLEOwiAUAP_lrSqBBzyB0d3NvXlQsNWmTVpqYoz_bpo46Hp3uRc0vNauWZc8N30LAZSD_S-MnO553Ex74_E6iTSNde6j2BLxtYs4T20eTt_2b9Dx0kEANI6YrEyGYy5kC2nD1BpNuZikc1akrCkUVSnZo3ZomaNXxktH5I6wh4GX2nCq_aOvz20pkQ7SHfB4QQzGB7TCeXSedlIGKeH9AZkjRLs:1wziuU:ah7eUhcVlopB6YkChA7krHVvIqtVAWGm19UUEY1hKM4', '2026-08-27 23:49:26.000000'),
('c5wztyeho78pjmdpq03e7vy7mfgt8zfr', '.eJxVjMsOwiAQAP9lz4YUWFbo0Xu_oVlgkaqhSR8n47-bJj3odWYybxh53-q4r7KMU4YetIfLL4ycntIOkx_c7rNKc9uWKaojUadd1TBned3O9m9Qea3Qg0FPTK5LyFEKuUIWmTJakoLJimjSDgtFXYoEY71xzDFoDJ0n8lf4fAEKQTe7:1wzit4:ltU7IGWoh6dFVDNM2YQ4JSPRPOmcO3Et25IkMmnY0OM', '2026-08-27 23:47:58.000000'),
('ca3tebw8rzz54bfq5fo0wr44x5qdw8q9', '.eJxVjMEOwiAQBf9lryphlwKFo3dv3pulgK02bVLQxBj_3TTxoNc3M-8FHd_r0N1LWrsxggcF-98tcH9L8wbilefLIvplrusYxKaILy3itMQ0Hb_u38HAZdhqVK3NRC5k5aLB3GrGHHrDMTaBU1CksyYKGVuZ0UVlyRm0KVhqOBnYw8SldtzX8THWJ3ggSeYg2wPhGa0n6bUR2Dhj9E5KLyW8P5ypRSI:1wxSvI:47AjQFVt7HK1m9MRWy5WVN5Pu9wpvn2n5AtbJ7fwZDM', '2026-08-21 18:20:56.000000'),
('co2vus0lpkxhh1m9b1g07p14tj756cou', '.eJxVjMEOwiAQBf9lrypZFoHC0bs3781SwFabNinUxBj_3TTxoNc3M-8FLa-1b9eSlnaI4EHB_ncL3N3TtIF44-k6i26e6jIEsSniS4s4zzGNp6_7d9Bz6bdaqsZmIheyctHI3GiWOXSGYzwGTkGRzpooZNlgli4qS85Im4KlIycDexi51Ja7OjyG-gQPhGQO2BxIX4i8RK-VsE5pdDtEjwjvD5ycRSA:1wyzM5:MrIDRTGr6kybFOz8qPv5lYU4j2ZsEC4VxPcMX4GhU4A', '2026-08-25 23:10:53.000000'),
('cuq01xi4i8w2pz1rooklb5bjg1g6aokq', '.eJxVjsEKwjAQBf9lr2rYxO6mzdG7N-9lk6y2WlqwURDx36XQg17fDMN7QyuP0rWPWe9tnyGAhe3vFiXddFxAvsp4mUyaxnLvo1kUs9LZHKesw2F1_wKdzB0E0Bxp3zAxJZ8IxXK2SXBfq49RMXtVVakk-jpT1PrsnWRsSJV8zXF5NchcWkmlf_blBQEcOt4h76w92So4FywbImbfbBADIny-0zpF5A:1wXgId:vt0oWz6um7i_bbZJTh4WuQazs9wE7GWWJk8kEbZLR20', '2026-06-11 15:22:27.000000'),
('eqhfy6adf9r29yeh91m8iizjqso7we9h', '.eJxVjMEOgjAQBf9lr0Kzu4VCe_TuzTvZ0lZQA4kUE2P8d0PCQa9vZt4bOlnz0K1LfHRjAAcait_NS3-L0wbCVabLrPp5yo_Rq01RO13UaQ7xftzdv4NBlmGrSbdNYrY-aRsMpbYWSr43EkLlJXrNdaqZfaIWE9mgG7aGmugbriQaKOAuS-6kz-NzzC9wwMimxLYke8bKkXGICslUmg6IDhE-X5v2RQ8:1wwXia:rqxcnbPxix5RL6fQb0FcW3qwP-JCi7s1Rig9VaEVNgA', '2026-08-19 05:16:00.000000'),
('g6tjoltxqjulgon3lfv3o7ymqmhamljw', '.eJxVjMsKwjAQAP9lr9qwea1Jjt69eS-bNLHV0oKNgoj_LoUe9DozzBtaftS-fSz53g4dBJAO9r8wcrrlaTXdlafLLNI81fsQxZqIzS7iNHd5PG7t36DnpYcAyjhispgMx1zIFtKGqTOacjFJ5yxJWlMoylKyV9opyxy9NB4dkTvAHkZeasupDs-hvtYlKmrQNcqfpQ3KBlTCK-Od3iEGRPh8AZhrRK0:1x0KvX:c50SmbrG2SPJ2-pKrVdDEFO5SwplmYa-2c3XFrb_QeA', '2026-08-29 16:25:03.000000'),
('gjm20fb81ygqpdlok3sicrhsmju2knm0', 'eyJsYW5ndWFnZSI6InN3In0:1wZAac:Rj2CKgfaIWnT29GIBlthSVuNEmV7iAtBLoDmb-N2OPQ', '2026-06-15 17:55:10.000000'),
('gprur4m6sd25za10hleot3czw7xye8g5', '.eJxVjMsOwiAQAP9lz4YUWFbo0Xu_oVlgkaqhSR8n47-bJj3odWYybxh53-q4r7KMU4YetIfLL4ycntIOkx_c7rNKc9uWKaojUadd1TBned3O9m9Qea3Qg0FPTK5LyFEKuUIWmTJakoLJimjSDgtFXYoEY71xzDFoDJ0n8lf4fAEKQTe7:1wzitt:jCqE_xRQk7mtRqlv_yk421c7c_T0cW_V9EkYndAjJVM', '2026-08-27 23:48:49.000000'),
('gt8bhzunjhhwwdfs03b40cr7o0ed2j0v', '.eJxVjLEOgjAUAP-lq9C8vpY-2tHdzZ082iIogQSKiTH-uyFh0PXucm_R8Jb7ZlvT0gxReIGi-GUth0eadhHvPN1mGeYpL0Mr90QedpWXOabxfLR_g57Xft9yq4g01R0HoqDQJK0ZHSDbDmxlkKw1VbAxYhUCOAUdRO2U1Ukpx6IQI6-54ZCH55Bf-xLQllCXSFfUXhkPTmLlFNAJwAOIzxciuEO7:1wzjIP:J7hxcnTpwO6NPKjvAE8Rb8oxs-KgleVkUp9j8ql3Ays', '2026-08-28 00:14:09.000000'),
('gx811s1fofltbk728bqmx7ya3r4330de', '.eJxVjL0OgjAURt_lrkLT3tIfOrq7uZNb2gpKIKHFxBjf3ZAw6Pqdc743dLSVodtyXLsxgAMJ1e_mqX_EeQfhTvNtYf0yl3X0bFfYQTO7LCFO58P9OxgoD3stpDUJsfVJtkGLZBWJ5HtNITSeopeokkL0SVieRBukwVYLE73BhqKGCibKpaO-jM-xvMABctQ1t7WwV2GdapyUzDRKGXXi3HEOny-drUUt:1wwOxF:1O-n5CVvPslU3h7SQ197PtLMEBDfBQx__yEbI8JYTAM', '2026-08-18 19:54:33.000000'),
('hxdvcwlmkuwhq10cqbnz9q1f7any4cnn', '.eJxVjLuOwjAQAP9lW8Bab-xl7ZKe7vpo_YAEokQi5qTTiX9HSBTQzozmH3q9t6G_r_XWjwUiWITtJ0yar3V-mXLR-byYvMztNibzSszbrua4lDod3u3XYNB1gAhZvXLOVkVKYZGQiiPx1mU6EQVxSaqeQgrsbbVJ9sllZI-exWntGLYw6dp6zW38HdsfRCAk3qHsyP-Qjd0-dmwoIFu3QYyI8HgCqYtEzQ:1wyypu:-YS1EWBT4Jj8U3JvzX6XfwMGp0z3CBwfhn6Z9-Mras4', '2026-08-25 22:37:38.000000'),
('if3stre8v50v0cwmylehi6hnwvlss8ga', '.eJxVjMEOgjAQBf9lr0Kz3UJbevTuzTvZ0lZQAgkUE2P8d0PCQa9vZt4bWt5y325rXNohgAMFxe_muXvEaQfhztNtFt085WXwYlfEQVdxmUMcz4f7d9Dz2u-1VNYkosYn1QQtk61ZJt9pDqHyHL2iOtVEPkmLSTZBGWq0NNEbqjhqKGDkNbfc5eE55Bc4ICRdoi1JXgldbR1qUaE1Gk-IDhE-X5xtRRw:1wxWJS:COiD3bfXKvLOex6-U70Xia0C44fVtH_8fEJpJtN_IkI', '2026-08-21 21:58:06.000000'),
('ifx3ykoh66o5yfyceg8w147g2m7ohs89', '.eJxVjMEOgjAQBf9lr2Kzu5WW9ujdm3eypa2gBBKpJsb474aEg17fzLw3tPIofftY0r0dInjQUP1uQbpbmlYQrzJdZtXNU7kPQa2K2uiiTnNM43Fz_w56Wfq1Jt3YzOxC1i4ayk0tlENnJMZDkBQ017lmDpkazOSituwM2RQsHyQZqGCUpbTSleE5lBd4YGSzx2ZP9kzsCb12qmZGcjtEjwifL5wrRRY:1wvwAp:vb3R38lVNcCGvzuKxQ9tTEGsLFh2iD-Dc2WjaarSiYk', '2026-08-17 13:10:39.000000'),
('jo50pg88tfx0cm99bqoejbv16itfx79p', '.eJxVjLEKwjAQQP_lVjVcksuZZnR3cy-XNLHV0oKNgoj_LgUHXd97vBe0cq99e1_yrR06CKA9bH9hlHTN02q6i0znWaV5qrchqjVRX7uo49zl8fBt_wa9LD0EMORZ2GEiibmwK2xJuCPLuVCyOWvWjgpHXUpujPXGicRGU4Oe2e9hC6MstZVUh8dQn-sSDe_Q78z-ZExwNpBXXmti3CAGRHh_AJgjRKU:1wziyi:xZjc_2xyl9YMwwszPvoDSF0iCrF6c22DXjsoRPGGBkQ', '2026-08-27 23:53:48.000000'),
('lafj990g41ehr70rn1l9r3h9i58jdops', '.eJxVjDsOwjAQBe-yLWCt1_G3pKejj9axTQJRIiUGCSHujiJRQPtm5r2g5Xvt2_ual3ZIEEDB_neL3N3ytIF05ekyi26e6jJEsSniS1dxmlMej1_376Dntd9qqZwtRD4W5ZORxWmWJXaGU2oi56hIF00Ui3RYpE_KkjfS5mip4WxgDyOvteWuDo-hPiEAIZkDuoP0Z9kEwkBWoEPyeocYEOH9AZyeRR0:1wwh9X:KNW3NvXM3J7Gcq15Ala65Sj4pOF_3W_0KwpNNcn8bx0', '2026-08-19 15:20:27.000000'),
('lazymbva39pkx7rdowt4o5zmnhxs765t', '.eJxVjDsOwjAQBe-yLWCt14l_JT0dfbSObRKIEik2SAhxdxSJAto3M-8FHd_r0N1LWrsxggcF-98tcH9L8wbilefLIvplrusYxKaILy3itMQ0Hb_u38HAZdhqqazJRC5k5aKW2bYsc-g1x9gETkFRm1uikKXFLF1UhpyWJgVDDScNe5i41I77Oj7G-gQPhKQPaA_SnGXjsfFohFXaoNshekR4fwCc5kUk:1wvxwe:Uq5MSdn9qI_jKM7oDufPJzKXFcd_V_qm3xAC29XBC24', '2026-08-17 15:04:08.000000'),
('lu91ijg60f0c1gkadulqmyr5y2d9s5n2', '.eJxVjsEOgjAQBf9lr0KzLVBoj969eSfbbSsogYQWE2P8d0PCQa9vJpP3hp62PPRbCms_erCgJBS_oyN-hHkn_k7zbRG8zHkdndgVcdAkLosP0_lw_wIDpQEsVOyjNuwaHdgx-8ioQ-RKy8Z0WLeq9dGQZ6e9DC5KJBM7JCe17BrjFBQwUco9cR6fY37tV1HpErtStVelbI1WoTAGJcoTokWEzxcpFUYy:1wzilh:5KXlrtZxed55toQuLayTpSXTZIvNJdYZ_PUl-aZG9zM', '2026-08-27 23:40:21.000000'),
('lyomlxpzochibxnpn7pr4isgmmwcyy60', '.eJxVjssKwjAQRf9lttowSc2jWbp35z5MktFWSwtNKoj471Jwodt7Dof7gkBr7cNaeAlDBg8S9r9bpHTnaQP5RtN1Fmme6jJEsSniS4s4zZnH49f9C_RUevDAOeq2M9roZJNGkibLRNg6tjEyZsvMTAeK1mUd2V2sooydZtbWmbi9GqnUQKkOj6E-wYNCZRo0jcSzlF6iV51w2Fp0O0SPCO8P0mdF1Q:1wXGpJ:6OdvoqiTS0IzNW1PxwI1POvOl8VVhtBYtnXvCBk-dF8', '2026-06-10 12:10:29.000000'),
('m0f80q73alhiz8cbzfj1feibddbbr2px', '.eJxVjL0OgjAURt_lrkLT3kL_Rnc3d3JLW0EJJLSYGOO7GxIGXb9zzveGjrYydFuOazcGcCCh-t089Y847yDcab4trF_mso6e7Qo7aGaXJcTpfLh_BwPlYa-FNDohWp-kDUok05JIvlcUQuMpeoltahF9EoYnYYPUaJXQ0WtsKCqoYKJcOurL-BzLCxwgR1VzU6O8onRCOWmZaVSj-Ylzxzl8vp0LRSU:1wyHQd:3RIZBOrGODHpz2bd_zYmgoAl5CuY8F5Vfgc_YiqjKEI', '2026-08-24 00:16:39.000000'),
('mdsdryv16imo9ovigw38zam9rzu8xzwc', '.eJxVjMEOgjAQBf9lr0LT3UKhPXr35p1saSsogYQWE2P8d0PCQa9vZt4bOt7y0G0prN3owYKC4ndz3D_CvAN_5_m2iH6Z8zo6sSvioElcFh-m8-H-HQychr1G1TaRyLiojNcY25oxul6z95Xj4BTVsSZyEVsZ0XjVkNHYBNdQxUFDAROn3HGfx-eYX2CBJOlS6hLpimRRW0JhjCLEk5RWSvh8AZvERRI:1wY0o9:go8PvT7kCUZgG8H09lY7Uz8TGjdK-DhgFf2xmyMb1ls', '2026-06-12 13:16:21.000000'),
('nhp8wb6gesw9ibw8hnmmb25dio8p2iyc', '.eJxVjsEKwjAQBf9lr9qwic2a5Ojdm_ey2SS2Ki3YKIj471LoQa9vhuG9oeNH7bvHnO_dkCCA0bD9HSPLNY8LSRcez5OSaaz3IapFUSud1XFK-XZY3b9Az3MPAXaSCnmJlrJEkVQEKRfZkbbeYbs3-1Q8J4mUdI5FI_vikKMm7ayPBrZw47l2LHV4DvW1XEVDDbrG-JOm0LpgnLKWtG03iAERPl8qyUZN:1x0MEG:DA9TbO6kj22G5yvNfAVI6W-B9X2dIreWQD1DMURU3b4', '2026-08-29 17:48:28.000000'),
('ni5wb7tftu0ucu3i3tay6pk3h40dq9f1', '.eJxVjLsOwjAMAP_FM4pcx0loR_Z-Q-TGCSmgVupjQvw7qtQB1rvTvSHKvtW4r3mJo0IHAS6_bJD0zNMh9CHTfTZpnrZlHMyRmNOupp81v25n-zeoslbogDCzklJ7teKk9Q7R-eCpFGIsxTEWtMINS_ENJlFSa6nxPHhOOQT4fAHA-Db-:1wyz5o:TcGG3rYmSHnb9A7JC2-PsvGXnSnRDa4y7zgvsBSlpg0', '2026-08-25 22:54:04.000000'),
('nzv4cfo325mxr2sgrrcc2eu0dg7z64xr', '.eJxVjMEOgjAQBf9lr0Kz3dJSevTuzTvZ0lZQAgkUE2P8d0PCQa9vZt4bWt5y325rXNohgAMFxe_muXvEaQfhztNtFt085WXwYlfEQVdxmUMcz4f7d9Dz2u-1VLZORI1PqglGJqtZJt8ZDqHyHL0inTSRT9Jikk1QNTVG1tHXVHE0UMDIa265y8NzyC9wQEimRFtSdUXrSDpCYUgr0idEhwifL5wmRRU:1wyPvl:_qxYO_B5pvL-VC_eIThm91TTYd7yJm4BrR0JOKwYIBo', '2026-08-24 09:21:21.000000'),
('o5h8xc5ids5ycon3kqdagy0zmqwn5gzg', '.eJxVjLEOgyAURf_lrVUCD0Fk7N6tu3kIqK3RRLBN0_TfGxMX13vOuV-YaO436gNYSG8ooKUtD-2WwtqOHizI8-aoe4Z5B_5Bc7-wbpnzOjq2K-ygid0WH6br4Z4OBkrDXgtp6ojYuCgbr0U0ikR0nSbvK0fBSVRRIbooDI-i8bLGRos6uBorChoKmCjllro8vsb8AQvIUZdcl0LfhbJKWYlMc2OkvHBuOYffHzxdSj0:1wZW8S:4QE3uYFXGuwACQNtLuI0C3-m4Ygi3CIv9mBhQk4XV-w', '2026-06-16 16:55:32.000000'),
('o9ojuv1olz96lz2uvw881l696tt15mda', '.eJxVjMEOwiAQBf9lrypZFqHA0bs3781SwFabNinUxBj_3TTxoNc3M-8FLa-1b9eSlnaI4EHB_ncL3N3TtIF44-k6i26e6jIEsSniS4s4zzGNp6_7d9Bz6bdaKttkIheyctHIbDXLHDrDMR4Dp6BIZ00UsrSYpYuqIWdkk0JDR04G9jByqS13dXgM9QkeCMkc0B5IX6TyiF4bYY1zxu4QPSK8P51FRS8:1wyqls:zeFKMSe5VvkUU-1gxBMMgKKCo55fPKEYFIXZBY0Sd4Q', '2026-08-25 14:00:56.000000'),
('p39phw0h8z5wn9z1vgar919n28pynq0h', '.eJxVjDsOwjAQBe-yLWDtrhP_Sno6-mgd2ySAEokYJIS4O4pEAe2bmfeCTu516O5LvnVjggAatr9blP6SpxWks0ynWfXzVG9jVKuivnRRhznl6_7r_h0MsgxrTdrZwuxj0T4ZKq4VKrE3klITJUfNbWmZYyGHhXzSlr0hm6PlRrKBLVxlqZ30dXyM9QkBGNns0O7QHZlCi6Eh5WzjyG8QAyK8P5zLRSQ:1whaAE:vxT6WUB766-DoBHADbSP46CgUhu2ymk3VTz6LDf7Hec', '2026-07-08 22:50:42.000000'),
('pnpr8dkh40nv660ykbuvmv4hjo5ze326', '.eJxVjssKwjAQRf9ltmqYJDavpXt37stkkthqaaFNBRH_XQoudHvP4XBf0NJau3Zd8tz2CQIoCfvfMRLf87iRdKPxOgmexjr3UWyK-NJFnKeUh9PX_Qt0tHQQQHMqxnNsTObInAqjyYW1kY13eLTKpuIpcTRJ5lgkki8OKUojXeOjgj0MtNSWuPaPvj63q6jMAd1B2YvSAU04WuGldV7vEAMivD8qhEZP:1wzjBH:kGX3U_YxminN4iQkWTRkJWUU9jaMR9HOoWc7fI968VU', '2026-08-28 00:06:47.000000'),
('q04b6oocmyzhinsgwgzrrhgu9mq9lj0b', '.eJxVjMsOgjAQRf9ltkIznUJfS_fu3JMpbQU1kEgxMcZ_NyQsdHvPOfcNHa9l6NYlPboxggcF1e8WuL-laQPxytNlFv08lccYxKaInS7iNMd0P-7u38HAy7DVUlmTiVzIykUts21Z5tBrjrEJnIKiNrdEIUuLWbqoDDktTQqGGk4aKrjzUjruy_gcyws8EJKu0dbUnNF5Ml6haG1jpD0gekT4fAGdMEUn:1wyQxn:qIbNMDw63dZUFIAYm7jMTKyg7g8XMUZjaN3HLp82d4Y', '2026-08-24 10:27:31.000000'),
('q1tf0bj5r5vdjmelnvizeghnvdn5xvsz', '.eJxVjMEOgjAQBf9lr0LT3UJbevTuzTvZ0lZQAgkUE2P8d0PCQa9vZt4bWt5y325rXNohgAMFxe_muXvEaQfhztNtFt085WXwYlfEQVdxmUMcz4f7d9Dz2u81KmsSUeOTaoLGZGvG5DvNIVSeo1dUp5rIJ7QyYROUoUajid5QxVFDASOvueUuD88hv8ABSdKltCWZK1qH2pESGlVN1UlKJyV8vpzrRR4:1wzeeI:JaWih9air5gxiiLu8nSvjPZA0mzG4H09vBwtrM6eHdw', '2026-08-27 19:16:26.000000'),
('qhdb98axtrzxflto63op2jtrl7uedpg1', '.eJxVjMsKwjAQAP9lr2rYvNZtjt69eS-bNLHV0oKNgoj_LgUPep0Z5gWt3Gvf3pd8a4cOAmiG7S-Mkq55Wk13kek8qzRP9TZEtSbqaxd1nLs8Hr7t36CXpYcAxjEJeUxOYi7kC1kn1DlLubhkc9akvSsUdSm5MZaNF4mNdg0yEe9hC6MstZVUh8dQn-sSDe2Qd6Y5aR-MD2gVGWbiDWJAhPcHmI9EsQ:1x0KvX:owIju7UIzA7JaVUUsTWTe5IMknQT0Or7GLahc2wErqA', '2026-08-29 16:25:03.000000'),
('r80v56t1bj53vn0gc9ckg36u9p55waog', 'eyJsYW5ndWFnZSI6InN3In0:1wZ8sh:bR3WZc3k2M7y4mDE2oJY9ErrEyo-BJ6Y2NbVMHP5RMs', '2026-06-15 16:05:43.000000'),
('r8wjzsxmzzdyqju8hnitcijq9sjwqvvx', '.eJxVjL0OgjAURt_lrkLT3tIfOrq7uZNb2gpKIKHFxBjf3ZAw6Pqdc743dLSVodtyXLsxgAMJ1e_mqX_EeQfhTvNtYf0yl3X0bFfYQTO7LCFO58P9OxgoD3stpDUJsfVJtkGLZBWJ5HtNITSeopeokkL0SVieRBukwVYLE73BhqKGCibKpaO-jM-xvMABctQ1t7UwV6EcGieRSaWs5SfOHefw-QKdEkUk:1wvzFP:cARmSZUNsbywOiPgNF9ZDMFOiPYewiOJImQ6OZ0uXfU', '2026-08-17 16:27:35.000000'),
('sa5bkwtsbl4rc75b2pnxos2bei7id2bb', '.eJxVjMEOgjAQBf9lr2qzu6UFevTuzTvZ0lZQAgmtJsb474bEg17fzLwXdHIvQ3fPce3GAA407H83L_0tzhsIV5kvi-qXuayjV5uivjSr0xLidPy6fweD5GGrSTd1Ym590m2wlBojlHxvJYTKS_SaTTLMPlGDidqga24t1dHXXEm0sIdJcumkL-NjLE9wwMj2gPZAfCbtNLkKlSE01OwQHSK8P5tRRQw:1wY1z2:aOuujMfpcSCclWj237wEsvau-VzE3ezvAglawZWzrOI', '2026-06-12 14:31:40.000000'),
('tiojfgxrycvb6w3an4ib199k0z2g5rfz', '.eJxVjsEKwjAQBf9lr9qwSd0kzdG7N-9lk6y2WlpoU0HEf5eCB72-GYb3gpbX0rXrInPbZwigYf-7RU53GTeQbzxeJ5Wmscx9VJuivnRRpynLcPy6f4GOlw4CSI5UN5YsJZcIWdusE2PtxcUomJ2ICB84Op8pir84wxkbEiHnbdxeDbyUllPpH315QgCDxlZoK2zOxgTtgjbKk6Wm3iEGRHh_ANPbReg:1wX4ky:pH2JzCjqnkpa911t4EpjWeSqlZqb-umzP2Bjk6ptyfY', '2026-06-09 23:17:12.000000'),
('tk3g4yh80jvyc3eqv5d77o7w9bf784xr', '.eJxVjssKwjAQRf9lttowSc2jWbp35z5MktFWSwtNKoj471Jwodt7Dof7gkBr7cNaeAlDBg8S9r9bpHTnaQP5RtN1Fmme6jJEsSniS4s4zZnH49f9C_RUevDAOeq2M9roZJNGkibLRNg6tjEyZsvMTAeK1mUd2V2sooydZtbWmbi9GqnUQKkOj6E-wYNCZRo0jcSzkl53XlmBBhHtDtEjwvsD0r1F1A:1wXQxL:5I8iZasIUwFgTL2KwUQH8NFEj6XCCiYaSWUM_rY-biA', '2026-06-10 22:59:27.000000'),
('uhv3jmrdjpi5po4kg9l80rfl20xgt9c7', '.eJxVjMEOgjAQBf9lr0Kz3UJLe_TuzTvZ0lZQAgkUE2P8d0PCQa9vZt4bWt5y325rXNohgAMFxe_muXvEaQfhztNtFt085WXwYlfEQVdxmUMcz4f7d9Dz2u-1VI1JRNYnZYOWqalZJt9pDqHyHL2iOtVEPskGk7RBGbJamugNVRw1FDDymlvu8vAc8gscEJIusSmJrmidQqe0kFrXRp0QHSJ8vpysRSA:1wxi3g:zBBc_sUkRhm0TxJ6Ik0d8TZ_LYBi187zjcsnDreR4Yc', '2026-08-22 10:30:36.000000'),
('utgre0hrw5xf3ketfk5jaatmam7qdxoc', '.eJxVjsEOwiAQBf9lrypZoCBw9O7Ne7MsYKtNm7RoYoz_bpr0oNc3k8l7Q0uP2rWPJc9tnyCAkrD_HSPxPY8rSTcar5PgaaxzH8WqiI0u4jylPJw29y_Q0dJBAM2pWM_R2MyRORVGmwtrK4132BzVMRVPiaNNMscikXxxSFFa6YyPCvYw0FJb4to_-_par6KyB3QH5S4KQ6OD8cJ4bZ3cIQZE-HwBKnFGTA:1x03Qd:bLom9EvIlX8N1Abj8xBxk-Twq0hWAJBE-6_SkKj1f_w', '2026-08-28 21:43:59.000000'),
('uwxgxy082t48j67zl43lyxwaemqi7h4e', '.eJxVjsEKwjAQBf9lr7ZhE9ttkqN3b97LZpPYqrRgoyDiv0uhB72-GYb3hp4fZegfS7r3YwQPRkP1OwaWa5pWEi88nWcl81TuY1Croja6qOMc0-2wuX-BgZcBPOwlZnISWkoSRGIWpJRlT7p1FpvOdDE7jhIo6hSyRnbZIgdN2rYuGKjgxkvpWcr4HMtrvYqGarS1sSd0viWvUVFDHXY7RI8Iny8qZEZI:1wztJi:1kzdg0sNZI8F0ciW1oTk4roK6_taYwRPXQpgbgBXCeQ', '2026-08-28 10:56:10.000000'),
('v9969x4zgymlp3k6has2agvu9w60pel6', 'eyJsYW5ndWFnZSI6ImVuIn0:1wZAQc:YtkobOARocWipqdCgMnMRwnmsQ3NhwZv0W7NZUzOrgU', '2026-06-15 17:44:50.000000'),
('wfjh1k3q0j4jiu3gkd28izr961l642oy', '.eJxVjsEKwjAQBf9lr9qwad0kzdG7N-9lk6y2WlpoUkHEf5eCB72-GYb3go7X0ndrlqUbEnjQsP_dAse7TBtIN56us4rzVJYhqE1RX5rVaU4yHr_uX6Dn3IMHSYGa1pChaCMha5N0ZGyc2BAEkxUR4QMH6xIFcRdbc8KWRMg6E7ZXI-fScSzDYyhP8FBjbSo0lcYzOk_aa61aagzZHaJHhPcH0ylF4A:1wXEeV:S6QddbwN8dZZInUNq75oZR3R0B_mXUTyCc-HVAPcYTM', '2026-06-10 09:51:11.000000'),
('wfswxypdhb1h2tfzi43ckytemrxbdbmy', '.eJxVjssKwjAQRf9ltmqYTJPJY-nenfuSSVpblRZsFET8dym40O09h8N9QZvudWjvS3drxwIRyML2d5SUL920knJO02lWeZ7qbRS1KupLF3WYS3fdf92_wJCWASJoCSFIylY3nEvRKL4n7B17draRPndBiJvkjUG23jH3hNpIIeNcEQNbuKaltinX8THW53oViXfod-SORLHBqI1ybDGEDWJEhPcHhEREcA:1wzibv:5goabpgjK8clvoi0W6yWYjDeBeYvphuHW3_23rtYroE', '2026-08-27 23:30:15.000000'),
('wpv2ix1ynq72e7bkfygyxhohep154ixz', '.eJxVjDsOwjAQBe-yLWCt1_G3pKejj9axTQJRIiUGCSHujiJRQPtm5r2g5Xvt2_ual3ZIEEDB_neL3N3ytIF05ekyi26e6jJEsSniS1dxmlMej1_376Dntd9qqZwtRD4W5ZORxWmWJXaGU2oi56hIF00Ui3RYpE_KkjfS5mip4WxgDyOvteWuDo-hPiEAIZkDmoOkM9rQyEBOOPRG6R1iQIT3B5yRRSE:1wXwW8:I2ekdZjBNQiECU2q05QUMRKWBxdoDPVOEQVmAsnDmIM', '2026-06-12 08:41:28.000000'),
('wvlb0tpu8fe5tjh4cp51echgu9gsnk3b', 'eyJsYW5ndWFnZSI6InN3In0:1wZAjC:mQH-xM4SiBbixO44hV8WMLswK19_vSBlDJjtUvBcTOA', '2026-06-15 18:04:02.000000'),
('xfcsxw0eoj4tzu2xx5yq0037kn6mt57q', '.eJxVjsEOgjAQBf9lr0qzBbYtPXr35p1s21VQAgkUE2P8d0PCQa9vJpP3hpbX3LXrInPbJ_Cg4fi7BY4PGTeQ7jzeJhWnMc99UJuidrqo85RkOO3uX6DjpQMPkgJVjSFD0UZC1ibpyFg5sSEIJisiwjUH6xIFcVdbcsKGRMg6E7ZXAy-55Zj7Z59f4KHE0hRoCo0XXfvSeqqUI2wqPCB6RPh8AdMeRdw:1wXJuL:a-doL1-daiZD7XJMEXu7qfb5fFeVLdmmGHmJ0icT8to', '2026-06-10 15:27:53.000000'),
('xivmymvh5m9mlx7f1ldcz41ozlwzuao8', '.eJxVjsEKwjAQBf9lr2rYTdrY5Ojdm_ey2SS2WlpoU0HEf5eCB72-GYb3gpbX0rXrkua2j-BBE-x_x8ByT-NG4o3H66RkGsvcB7Up6ksXdZ5iGk5f9y_Q8dKBByMxWyehtkmCSMyCNmUxlmrXYHXUx5gdRwk2UgqZkF1ukANZamoXNOxh4KW0LKV_9OW5XUVtD9gctLto9Ia8qRRV5JzdIXpEeH8AKaVGQQ:1x0PiA:ae8mhmrKobdFgQZS63IucIGTxZV8JJll3LAiCPY0BOU', '2026-08-29 21:31:34.000000'),
('xs73n0oj1yqhh3bvb55k8ksk452jpwhy', '.eJxVjDsOwjAQBe-yLcHyrr9xSU9HH61jmwRQIhGDhBB3R5FSQPtm5r2h40cduseS792YIICC5neL3F_ztIJ04ek8i36e6n2MYlXERhdxnFO-HTb372DgZVhrVN4VojYW1SaLxRvGEnvLKenIOSoyxRDFgl4WbJNy1Fp0OTrSnC00cOOldtzX8TnWFwQgSXYv_Z7MCXVAF9AIj5qM3kkZpITPF5yoRR0:1wyrxj:oJOYAa2tLEwoQImLns4l1cE44Hb3PMPOI3MjqZC6zFw', '2026-08-25 15:17:15.000000'),
('xufs0gv1m9ydz07qa0d4tkwfrjkf4icz', '.eJxVjMsKwjAQAP9lr9qw2bTN4-jdm_eyyaa2Ki3YVBDx36XgQa8zw7yg47UM3brkezcKBNAN7H9h5HTN02bkwtN5Vmmeyn2MakvU1y7qOEu-Hb7t32DgZYAAxqOQY9Pb3Ld945AMW82CIjra1mefelMbnVxMjCTeR7aWcmySlsZY2MONl9JxKuNjLE8IQEhtha4ieyIdjAmECtFpqneIARHeH7-SRT4:1wzhiq:pzcyqIIlwzYr_HisYtGsWMZa8EEZpuN-MnZjjd85HDI', '2026-08-27 22:33:20.000000'),
('xws2xer5k3lmc6jcftvbs2vg1j1htoj3', '.eJxVjLEOgjAUAP_lrULzWtpH6eju5k5eSysogQSKiTH-uyFh0PXucm9oect9u61xaYcOHEgLxS_0HB5x2k135-k2izBPeRm82BNx2FVc5i6O56P9G_S89uBAaUtMBoNmHxOZRJVm6nRFMelQxShJGp3Iy5RioyqrDLNvpG7QEtkaChh5zS2HPDyH_NqXqKhEW6rmKpVD4zSKGqWt6xOiQ4TPF5faRKU:1x0Hoc:QZy2YgP6fE0sjlIurm88OVVIVk5_VvpvJPFt1EHbHJI', '2026-08-29 13:05:42.000000'),
('z2us99kfdwxsol6wccrayo8a1b3skg2z', '.eJxVjMEOgjAQBf9lr0LTbmGBHr17895saSsogYQWE2P8d0PCQa9vZt4bLG95sFsKqx09GNBQ_G6O-0eYd-DvPN8W0S9zXkcndkUcNInL4sN0Pty_g4HTsNdKt01E7FzUnScV25pVdD2x95Xj4DTWsUZ0UbUyqs7rBjtSTXANVhwICpg4Zct9Hp9jfoEBlEilbEvEKyqjyaAWpImkOklppITPF5wtRRY:1wxtO3:Z50qiF5z11VJSNNjDJxj1qSIKO7bfP5q7CrJO1_Xzw0', '2026-08-22 22:36:23.000000'),
('z38x23inr6gwhx142m9h0mmz2a7xmoz7', '.eJxVjsEKwjAQBf9lr9qwSd0kzdG7N-9lk6y2WlpoU0HEf5eCB72-GYb3gpbX0rXrInPbZwigYf-7RU53GTeQbzxeJ5Wmscx9VJuivnRRpynLcPy6f4GOlw4CSI5UN5YsJZcIWdusE2PtxcUomJ2ICB84Op8pir84wxkbEiHnbdxeDbyUllPpH315QgCDxlZoK23O2gT0gUghusbYHWJAhPcH0v5F3A:1wY0gx:7lFg-LR42Dsdn-dZSBhiH-kv5l47wYltdtonXTQs6fU', '2026-06-12 13:08:55.000000'),
('zg5qa5e114zdl40unc5jms0r5kkv5jrb', '.eJxVjLEKwjAQQP_lVjVckuuZZHR3cy-XNLHV0oKNgoj_LgUHXd97vBe0cq99e1_yrR06CKAdbH9hlHTN02q6i0znWaV5qrchqjVRX7uo49zl8fBt_wa9LD0EMORYuMFEEnPhprAl4Y4s50LJ5qxZN1Q46lKyN9aZRiR6TR4ds9vDFkZZaiupDo-hPtclGt6h2xl3MjpYCgYV78mz3yAGRHh_AJhNRK8:1x04DM:05F9KLvQ4pYVBvUx9NuHn_YSr_yww6T-1ZPp6A945RE', '2026-08-28 22:34:20.000000'),
('zj7m40smkmtx8ri8fpgwljvj18jguos7', '.eJxVjMEOwiAQBf9lryphFwqUo3dv3pulgK02bVLQxBj_3TTxoNc3M-8FHd_r0N1LWrsxggcF-98tcH9L8wbilefLIvplrusYxKaILy3itMQ0Hb_u38HAZdhqVM5mojZk1UaD2TWMOfSGY9SBU1DU5IYoZHQyYxuVpdagTcGS5mRgDxOX2nFfx8dYn-CBJJmDdAe0Z5SetKdGOI2o9E5KLyW8P5w4RRY:1wvuW1:sXQAhGxQWA9YHeSB7MFUeVs8ITL7PRnDjAzz5801Poo', '2026-08-17 11:24:25.000000'),
('zszf5bvsyfx1okl0vn89w9o4swjk0yr0', '.eJxVjMEOgjAQBf9lr0LT3dIWevTuzTvZ0lZQAgkUE2P8d0PCQa9vZt4bWt5y325rXNohgAMFxe_muXvEaQfhztNtFt085WXwYlfEQVdxmUMcz4f7d9Dz2u81qtomosYn1QSDqdaMyXeGQ6g8R69IJ03kE9YyYROUpcagjd5SxdFAASOvueUuD88hv8ABSTKlNCXilZQjdFgJa5TS5iSlkxI-X5vJRRY:1wXoi2:1sn9YVIaFUOB8lt893Ectdt2g7olZiRYXHI7yBC8KOg', '2026-06-12 00:21:14.000000'),
('zzmm6ktv5qou07h2p5w77yvju8d2c5qv', '.eJxVjssKwjAQRf9ltmqY5tlm6d6d-5JkJrZaWmiiIOK_S8GFbu85HO4L-nCvQ38vvPYjgQdpYf87xpBuPG-ErmG-LCItc13HKDZFfGkRp4V4On7dv8AQygAeTKMM56ZNbNlRjrmLJrkudphi0I60Iw6OOSrdqUhExiXSlhpMrTU5wx6mUGofUh0fY31uV1HaA7YH6c5SeoVeoWjQWKt3iB4R3h8spEaA:1wzicA:Wj4Qznhr6jhukzGlwIn0HjKdtbHTew9K9GMyOAgU3pw', '2026-08-27 23:30:30.000000');

-- --------------------------------------------------------

--
-- Table structure for table `fedha_baptismlevyrate`
--

CREATE TABLE `fedha_baptismlevyrate` (
  `id` bigint(20) NOT NULL,
  `amount_per_member` decimal(10,2) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `community_id` bigint(20) NOT NULL,
  `financial_year_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `fedha_baptismlevyrate`
--

INSERT INTO `fedha_baptismlevyrate` (`id`, `amount_per_member`, `created_at`, `updated_at`, `community_id`, `financial_year_id`) VALUES
(1, 2000.00, '2026-08-25 10:14:14.000000', '2026-08-25 10:14:14.000000', 26, 4),
(2, 2000.00, '2026-08-25 10:14:30.000000', '2026-08-25 10:14:30.000000', 35, 4),
(3, 2000.00, '2026-08-25 10:14:44.000000', '2026-08-25 10:14:44.000000', 27, 4),
(4, 2000.00, '2026-08-25 10:14:56.000000', '2026-08-25 10:14:56.000000', 36, 4),
(5, 2000.00, '2026-08-25 10:15:22.000000', '2026-08-25 10:15:22.000000', 28, 4),
(6, 2000.00, '2026-08-25 10:15:35.000000', '2026-08-25 10:15:35.000000', 38, 4),
(7, 2000.00, '2026-08-25 10:15:46.000000', '2026-08-25 10:15:46.000000', 37, 4),
(8, 2000.00, '2026-08-25 10:15:57.000000', '2026-08-25 10:15:57.000000', 22, 4),
(9, 2000.00, '2026-08-25 10:16:08.000000', '2026-08-25 10:16:08.000000', 23, 4),
(10, 2000.00, '2026-08-25 10:16:19.000000', '2026-08-25 10:16:19.000000', 24, 4),
(11, 2000.00, '2026-08-25 10:16:30.000000', '2026-08-25 10:16:30.000000', 31, 4),
(12, 2000.00, '2026-08-25 10:16:43.000000', '2026-08-25 10:16:43.000000', 21, 4),
(13, 2000.00, '2026-08-25 10:16:54.000000', '2026-08-25 10:16:54.000000', 29, 4),
(14, 2000.00, '2026-08-25 10:17:07.000000', '2026-08-25 10:17:07.000000', 32, 4),
(15, 2000.00, '2026-08-25 10:17:23.000000', '2026-08-25 10:17:23.000000', 34, 4),
(16, 2000.00, '2026-08-25 10:17:35.000000', '2026-08-25 10:17:35.000000', 25, 4),
(17, 2000.00, '2026-08-25 10:17:46.000000', '2026-08-25 10:17:46.000000', 33, 4),
(18, 2000.00, '2026-08-25 10:18:07.000000', '2026-08-25 10:18:07.000000', 30, 4);

-- --------------------------------------------------------

--
-- Table structure for table `fedha_budgethead`
--

CREATE TABLE `fedha_budgethead` (
  `id` bigint(20) NOT NULL,
  `name` varchar(200) NOT NULL,
  `planned_amount` decimal(12,2) NOT NULL,
  `remarks` longtext NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `financial_year_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `fedha_budgethead`
--

INSERT INTO `fedha_budgethead` (`id`, `name`, `planned_amount`, `remarks`, `created_at`, `updated_at`, `financial_year_id`) VALUES
(3, 'Mishahara', 13920000.00, 'Inajumuisha Mapadre (2), Wanafunzi (1), Wapishi (2), na Usafi (3).', '2026-08-20 21:21:17.000000', '2026-08-24 01:32:46.000000', 4),
(4, 'Matumizi ya Nyumba ya Mapadre', 11260000.00, 'Chakula, Gesi, Umeme, Pasi, Mashine ya kufulia, na Wageni.', '2026-08-21 00:26:23.000000', '2026-08-24 01:32:46.000000', 4),
(5, 'Ukarabati', 16500000.00, 'TV/CCTV Nyumba ya Mapadre, Jikoni, Milango, Vyoo vya Walei, Sauti na Kinanda.', '2026-08-21 00:26:23.000000', '2026-08-24 01:32:46.000000', 4),
(6, 'Safari za Kitume', 3600000.00, 'Gharama za safari kwa Mapadre, Halmashauri ya Parokia, na Vyama vya Kitume.', '2026-08-21 00:26:23.000000', '2026-08-24 01:32:46.000000', 4),
(7, 'Mafuta ya Utume', 4200000.00, 'Mafuta ya kutembelea Vigango, Kanda, na Jumuiya pamoja na Safari za Nje.', '2026-08-21 00:26:23.000000', '2026-08-24 01:32:47.000000', 4),
(8, 'Matengenezo ya Magari na Genereta', 3318000.00, 'Bima ya Gari, Servisi ya Magari, na Matengenezo ya Jenereta.', '2026-08-21 00:26:23.000000', '2026-08-24 01:32:47.000000', 4),
(9, 'Michango Jimboni na Taifa', 37210000.00, 'Asilimia 10 Sadaka, Zaka, Tumaini Media, na mchango mkubwa wa Mavuno (20M).', '2026-08-21 00:26:23.000000', '2026-08-24 01:32:47.000000', 4),
(10, 'Michango ya Shirika', 9360000.00, 'Gharama za Malezi, NHIF (2), Integrity (2), na Solidarity ya Mapadre.', '2026-08-21 00:26:23.000000', '2026-08-24 01:32:47.000000', 4),
(11, 'Likizo na Mafungo', 3600000.00, 'Gharama za Likizo na Mafungo ya Kiroho kwa Mapadre wawili.', '2026-08-21 00:26:23.000000', '2026-08-24 01:32:47.000000', 4),
(12, 'Sherehe za Kanisa', 7500000.00, 'Komunio, Kipaimara, Krismasi, Pasaka, Kristo Mfalme, na Somo wa Parokia.', '2026-08-21 00:26:23.000000', '2026-08-24 01:32:47.000000', 4),
(13, 'Semina na Vikao vya H/W Parokia', 7700000.00, 'Vikao vinne, Semina za Wanandoa, Wanakwaya, VIWAWA, Watoto, WAWATA, na UWAKA.', '2026-08-21 00:26:23.000000', '2026-08-24 01:32:47.000000', 4),
(14, 'Shajala & Huduma za Kompyuta', 1995000.00, 'Vifaa vya ofisi ya mapadre/HWP, Bahasha za Zaka, Wino wa printer na Anti-Virus.', '2026-08-21 00:26:23.000000', '2026-08-24 01:32:47.000000', 4),
(15, 'Vifaa vya Misa', 6130000.00, 'Manunuzi ya Hostia, Divai ya Misa, Mishumaa, Vitabu vya Ndoa, na Kadi za Ubatizo.', '2026-08-21 00:26:23.000000', '2026-08-24 01:32:47.000000', 4),
(16, 'Usafi wa Mazingira', 2950000.00, 'Vifaa vya usafi (Fagio, Mops), Mpira wa maji, Jenereta la maji taka, Maua na Miti.', '2026-08-24 01:32:48.000000', '2026-08-24 01:32:48.000000', 4),
(17, 'Miradi', 30700000.00, 'Utekelezaji wa Ukamilishaji wa Pavings na Ujenzi wa Ukumbi mpya wa Parokia.', '2026-08-24 01:32:48.000000', '2026-08-24 01:32:48.000000', 4);

-- --------------------------------------------------------

--
-- Table structure for table `fedha_cashbookentry`
--

CREATE TABLE `fedha_cashbookentry` (
  `id` bigint(20) NOT NULL,
  `amount` decimal(12,2) NOT NULL,
  `date` date NOT NULL,
  `description` longtext NOT NULL,
  `system_notes` longtext DEFAULT NULL,
  `created_at` datetime(6) NOT NULL,
  `category_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `fedha_cashbookentry`
--

INSERT INTO `fedha_cashbookentry` (`id`, `amount`, `date`, `description`, `system_notes`, `created_at`, `category_id`) VALUES
(3, 450000.00, '2026-08-02', 'Sadaka ya Kapu - Dominika ya 18 ya Mwaka', NULL, '2026-08-21 19:40:25.000000', 3),
(4, 680000.00, '2026-08-02', 'Sadaka ya Kapu - Dominika ya 18 ya Mwaka', NULL, '2026-08-21 19:40:25.000000', 4),
(5, 520000.00, '2026-08-09', 'Sadaka ya Kapu - Dominika ya 19 ya Mwaka', NULL, '2026-08-21 19:40:25.000000', 3),
(6, 710000.00, '2026-08-09', 'Sadaka ya Kapu - Dominika ya 19 ya Mwaka', NULL, '2026-08-21 19:40:25.000000', 4),
(7, 490000.00, '2026-08-16', 'Sadaka ya Kapu - Dominika ya 20 ya Mwaka', NULL, '2026-08-21 19:40:25.000000', 3),
(8, 750000.00, '2026-08-16', 'Sadaka ya Kapu - Dominika ya 20 ya Mwaka', NULL, '2026-08-21 19:40:25.000000', 4),
(9, 1250000.00, '2026-08-05', 'Jumla ya Zaka zilizowekwa benki - Wiki ya Kwanza', NULL, '2026-08-21 19:40:25.000000', 2),
(10, 1850000.00, '2026-08-15', 'Jumla ya Zaka zilizowekwa benki - Wiki ya Pili', NULL, '2026-08-21 19:40:25.000000', 2),
(11, 150000.00, '2026-08-04', 'Malipo ya nia za Misa 30 za marehemu na shukrani', NULL, '2026-08-21 19:40:25.000000', 7),
(12, 850000.00, '2026-08-15', 'Sadaka ya Sikukuu ya Kupalizwa Bikira Maria', NULL, '2026-08-21 19:40:25.000000', 8),
(13, 350000.00, '2026-08-09', 'Mchango wa vyama - Matoleo ya WAWATA', NULL, '2026-08-21 19:40:25.000000', 9),
(14, 250000.00, '2026-08-16', 'Mchango wa vyama - Bahasha za UWAKA', NULL, '2026-08-21 19:40:25.000000', 10),
(15, 450000.00, '2026-08-03', 'Manunuzi ya vyakula vya mwezi vya Nyumba ya Mapadri', NULL, '2026-08-21 19:40:25.000000', 12),
(16, 65000.00, '2026-08-10', 'Kujaza mtungi wa Gesi ya kupikia Oryx (Kilo 15)', NULL, '2026-08-21 19:40:25.000000', 13),
(17, 1200000.00, '2026-08-20', 'Mishahara ya wafanyakazi wa ofisi (Katibu na Mtunza Bustani)', NULL, '2026-08-21 19:40:25.000000', 14),
(18, 400000.00, '2026-08-20', 'Posho za Makatekista wa vituo vya nje na Walinzi', NULL, '2026-08-21 19:40:25.000000', 15),
(19, 250000.00, '2026-08-01', 'Manunuzi ya tokeni za LUKU kwa ajili ya taa za Kanisani', NULL, '2026-08-21 19:40:25.000000', 16),
(20, 85000.00, '2026-08-05', 'Malipo ya bili ya maji DAWASA - Ofisi ya Parokia', NULL, '2026-08-21 19:40:25.000000', 17),
(21, 180000.00, '2026-08-07', 'Kununua boksi 2 za Divai ya Misa na katoni za Hostia', NULL, '2026-08-21 19:40:25.000000', 18),
(22, 45000.00, '2026-08-14', 'Makaa, mishumaa ya Altareni, na sabuni ya kufulia nguo za Misa', NULL, '2026-08-21 19:40:25.000000', 19),
(23, 750000.00, '2026-08-18', 'Gawio la Quota la mwezi lililotumwa Makao Makuu ya Jimbo', NULL, '2026-08-21 19:40:25.000000', 26),
(24, 320000.00, '2026-08-11', 'Matengenezo ya Maikrofoni 2 zisizo na waya na spika za nje', NULL, '2026-08-21 19:40:25.000000', 21),
(25, 150000.00, '2026-08-08', 'Mafuta ya gari (Diesel) - Safari ya Vikao vya Kanda', NULL, '2026-08-21 19:40:25.000000', 23),
(26, 120000.00, '2026-08-13', 'Gharama za chakula na vinywaji - Kikao cha Halmashauri ya Parokia', NULL, '2026-08-21 19:40:25.000000', 24);

-- --------------------------------------------------------

--
-- Table structure for table `fedha_cashcategory`
--

CREATE TABLE `fedha_cashcategory` (
  `id` bigint(20) NOT NULL,
  `name` varchar(100) NOT NULL,
  `category_type` varchar(10) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `default_budget_head_id` bigint(20) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `fedha_cashcategory`
--

INSERT INTO `fedha_cashcategory` (`id`, `name`, `category_type`, `is_active`, `default_budget_head_id`) VALUES
(2, 'Mishahara ya Mapadre na Wanafunzi', 'EXPENSE', 1, 3),
(3, 'Gharama za Kupokea Wageni wa Parokia', 'EXPENSE', 1, 4),
(4, 'Mifumo ya TV na CCTV Camera', 'EXPENSE', 1, 5),
(5, 'Posho za Safari za Mapadre', 'EXPENSE', 1, 6),
(6, 'Safari za Halmashauri ya Parokia', 'EXPENSE', 1, 6),
(7, 'Mchango wa Mavuno kwenda Jimboni (Quota)', 'EXPENSE', 1, 9),
(8, 'Servisi ya Magari na Matengenezo ya Jenereta', 'EXPENSE', 1, 8),
(9, 'Mafuta ya Safari za Nje ya Jimbo', 'EXPENSE', 1, 7),
(10, 'Michango ya Tumaini Media na Redio ya Jimbo', 'EXPENSE', 1, 9),
(11, 'Bima ya Afya ya Mapadre (NHIF)', 'EXPENSE', 1, 10),
(12, 'Manunuzi ya Chakula na Jiko Nyumbani', 'EXPENSE', 1, 4),
(13, 'Gesi, Umeme (LUKU) na Maji ya Nyumbani', 'EXPENSE', 1, 4),
(14, 'Mishahara ya Wapishi na Usafi', 'EXPENSE', 1, 3),
(15, 'NSSF na Michango ya Wafanyakazi', 'EXPENSE', 1, 3),
(16, 'Gharama za Mafungo ya Kiroho ya Mapadre', 'EXPENSE', 1, 11),
(17, 'Posho za Likizo za Mwaka za Mapadre', 'EXPENSE', 1, 11),
(18, 'Gharama za Komunio ya Kwanza na Kipaimara', 'EXPENSE', 1, 12),
(19, 'Sherehe za Krismasi, Pasaka na Somo wa Parokia', 'EXPENSE', 1, 12),
(20, 'Remittance ya Asilimia 10 (Zaka na Sadaka)', 'EXPENSE', 1, 9),
(21, 'Ukarabati wa Sauti, Vipaza Sauti na Kinanda', 'EXPENSE', 1, 5),
(22, 'Ukarabati wa Nyumba, Milango na Vyoo vya Walei', 'EXPENSE', 1, 5),
(23, 'Mafuta ya Gari (Vigango na Kanda)', 'EXPENSE', 1, 7),
(24, 'Bima ya Gari na Pikipiki za Parokia', 'EXPENSE', 1, 8),
(25, 'Gharama za Vikao vya Halmashauri ya Parokia', 'EXPENSE', 1, 13),
(26, 'Semina za Vyama vya Kitume (WAWATA/UWAKA/VIWAWA)', 'EXPENSE', 1, 13),
(27, 'Bahasha za Zaka na Shajala za Ofisi', 'EXPENSE', 1, 14),
(28, 'Wino wa Printa na Programu za Anti-Virus', 'EXPENSE', 1, 14),
(29, 'Manunuzi ya Hostia na Divai ya Misa', 'EXPENSE', 1, 15),
(30, 'Mishumaa ya Altareni na Vitabu vya Ndoa/Ubatizo', 'EXPENSE', 1, 15),
(31, 'Vifaa vya Usafi (Fagio, Mops, Sabuni)', 'EXPENSE', 1, 16),
(32, 'Matunzo ya Bustani, Maua na Miti ya Parokia', 'EXPENSE', 1, 16),
(33, 'Ukamilishaji wa Pavings za Compound', 'EXPENSE', 1, 17),
(34, 'Ujenzi wa Ukumbi Mpya wa Parokia', 'EXPENSE', 1, 17);

-- --------------------------------------------------------

--
-- Table structure for table `fedha_collectionbatch`
--

CREATE TABLE `fedha_collectionbatch` (
  `id` bigint(20) NOT NULL,
  `status` varchar(12) NOT NULL,
  `submitted_at` datetime(6) DEFAULT NULL,
  `approved_at` datetime(6) DEFAULT NULL,
  `notes` longtext NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `approved_by_id` bigint(20) DEFAULT NULL,
  `community_id` bigint(20) NOT NULL,
  `created_by_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `fedha_contribution`
--

CREATE TABLE `fedha_contribution` (
  `id` bigint(20) NOT NULL,
  `contribution_type` varchar(20) NOT NULL,
  `amount` decimal(12,2) NOT NULL,
  `date` date NOT NULL,
  `receipt_number` varchar(50) NOT NULL,
  `remarks` longtext NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `member_id` bigint(20) NOT NULL,
  `budget_head_id` bigint(20) DEFAULT NULL,
  `collection_batch_id` bigint(20) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `fedha_contribution`
--

INSERT INTO `fedha_contribution` (`id`, `contribution_type`, `amount`, `date`, `receipt_number`, `remarks`, `created_at`, `updated_at`, `member_id`, `budget_head_id`, `collection_batch_id`) VALUES
(2, 'ZAKA', 100000.00, '2026-01-15', 'ZAKA-2026-0001', 'Monthly tithe - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 35, NULL, NULL),
(3, 'ZAKA', 80000.00, '2026-01-15', 'ZAKA-2026-0002', 'Monthly tithe - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 36, NULL, NULL),
(4, 'ZAKA', 60000.00, '2026-01-15', 'ZAKA-2026-0003', 'Monthly tithe - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 39, NULL, NULL),
(5, 'ZAKA', 50000.00, '2026-01-15', 'ZAKA-2026-0004', 'Monthly tithe - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 40, NULL, NULL),
(6, 'ZAKA', 70000.00, '2026-01-15', 'ZAKA-2026-0005', 'Monthly tithe - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 48, NULL, NULL),
(7, 'ZAKA', 120000.00, '2026-01-15', 'ZAKA-2026-0006', 'Monthly tithe - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 51, NULL, NULL),
(8, 'ZAKA', 90000.00, '2026-01-15', 'ZAKA-2026-0007', 'Monthly tithe - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 56, NULL, NULL),
(9, 'ZAKA', 75000.00, '2026-01-15', 'ZAKA-2026-0008', 'Monthly tithe - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 61, NULL, NULL),
(10, 'ZAKA', 85000.00, '2026-01-15', 'ZAKA-2026-0009', 'Monthly tithe - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 65, NULL, NULL),
(11, 'ZAKA', 55000.00, '2026-01-15', 'ZAKA-2026-0010', 'Monthly tithe - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 69, NULL, NULL),
(12, 'ZAKA', 65000.00, '2026-01-15', 'ZAKA-2026-0011', 'Monthly tithe - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 71, NULL, NULL),
(13, 'ZAKA', 50000.00, '2026-01-15', 'ZAKA-2026-0012', 'Monthly tithe - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 74, NULL, NULL),
(14, 'ZAKA', 95000.00, '2026-01-15', 'ZAKA-2026-0013', 'Monthly tithe - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 77, NULL, NULL),
(15, 'ZAKA', 110000.00, '2026-01-15', 'ZAKA-2026-0014', 'Monthly tithe - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 82, NULL, NULL),
(16, 'ZAKA', 88000.00, '2026-01-15', 'ZAKA-2026-0015', 'Monthly tithe - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 86, NULL, NULL),
(17, 'ZAKA', 70000.00, '2026-01-15', 'ZAKA-2026-0016', 'Monthly tithe - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 91, NULL, NULL),
(18, 'ZAKA', 150000.00, '2026-01-15', 'ZAKA-2026-0017', 'Monthly tithe - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 97, NULL, NULL),
(19, 'ZAKA', 45000.00, '2026-01-15', 'ZAKA-2026-0018', 'Monthly tithe - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 99, NULL, NULL),
(20, 'ZAKA', 60000.00, '2026-01-15', 'ZAKA-2026-0019', 'Monthly tithe - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 100, NULL, NULL),
(21, 'ZAKA', 50000.00, '2026-01-15', 'ZAKA-2026-0020', 'Monthly tithe - January', '2026-07-03 15:13:47.000000', '2026-08-29 08:16:13.000000', 112, NULL, NULL),
(22, 'ZAKA', 100000.00, '2026-02-15', 'ZAKA-2026-0021', 'Monthly tithe - February', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 35, NULL, NULL),
(23, 'ZAKA', 80000.00, '2026-02-15', 'ZAKA-2026-0022', 'Monthly tithe - February', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 36, NULL, NULL),
(24, 'ZAKA', 60000.00, '2026-02-15', 'ZAKA-2026-0023', 'Monthly tithe - February', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 39, NULL, NULL),
(25, 'ZAKA', 50000.00, '2026-02-15', 'ZAKA-2026-0024', 'Monthly tithe - February', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 40, NULL, NULL),
(26, 'ZAKA', 70000.00, '2026-02-15', 'ZAKA-2026-0025', 'Monthly tithe - February', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 48, NULL, NULL),
(27, 'ZAKA', 120000.00, '2026-02-15', 'ZAKA-2026-0026', 'Monthly tithe - February', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 51, NULL, NULL),
(28, 'ZAKA', 90000.00, '2026-02-15', 'ZAKA-2026-0027', 'Monthly tithe - February', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 56, NULL, NULL),
(29, 'ZAKA', 75000.00, '2026-02-15', 'ZAKA-2026-0028', 'Monthly tithe - February', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 61, NULL, NULL),
(30, 'ZAKA', 85000.00, '2026-02-15', 'ZAKA-2026-0029', 'Monthly tithe - February', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 65, NULL, NULL),
(31, 'ZAKA', 55000.00, '2026-02-15', 'ZAKA-2026-0030', 'Monthly tithe - February', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 69, NULL, NULL),
(32, 'ZAKA', 65000.00, '2026-02-15', 'ZAKA-2026-0031', 'Monthly tithe - February', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 71, NULL, NULL),
(33, 'ZAKA', 50000.00, '2026-02-15', 'ZAKA-2026-0032', 'Monthly tithe - February', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 74, NULL, NULL),
(34, 'ZAKA', 95000.00, '2026-02-15', 'ZAKA-2026-0033', 'Monthly tithe - February', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 77, NULL, NULL),
(35, 'ZAKA', 110000.00, '2026-02-15', 'ZAKA-2026-0034', 'Monthly tithe - February', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 82, NULL, NULL),
(36, 'ZAKA', 88000.00, '2026-02-15', 'ZAKA-2026-0035', 'Monthly tithe - February', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 86, NULL, NULL),
(37, 'ZAKA', 70000.00, '2026-02-15', 'ZAKA-2026-0036', 'Monthly tithe - February', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 91, NULL, NULL),
(38, 'ZAKA', 150000.00, '2026-02-15', 'ZAKA-2026-0037', 'Monthly tithe - February', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 97, NULL, NULL),
(39, 'ZAKA', 45000.00, '2026-02-15', 'ZAKA-2026-0038', 'Monthly tithe - February', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 99, NULL, NULL),
(40, 'ZAKA', 100000.00, '2026-03-15', 'ZAKA-2026-0039', 'Monthly tithe - March', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 35, NULL, NULL),
(41, 'ZAKA', 80000.00, '2026-03-15', 'ZAKA-2026-0040', 'Monthly tithe - March', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 36, NULL, NULL),
(42, 'ZAKA', 50000.00, '2026-03-15', 'ZAKA-2026-0041', 'Monthly tithe - March', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 40, NULL, NULL),
(43, 'ZAKA', 70000.00, '2026-03-15', 'ZAKA-2026-0042', 'Monthly tithe - March', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 48, NULL, NULL),
(44, 'ZAKA', 120000.00, '2026-03-15', 'ZAKA-2026-0043', 'Monthly tithe - March', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 51, NULL, NULL),
(45, 'ZAKA', 90000.00, '2026-03-15', 'ZAKA-2026-0044', 'Monthly tithe - March', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 56, NULL, NULL),
(46, 'ZAKA', 75000.00, '2026-03-15', 'ZAKA-2026-0045', 'Monthly tithe - March', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 61, NULL, NULL),
(47, 'ZAKA', 85000.00, '2026-03-15', 'ZAKA-2026-0046', 'Monthly tithe - March', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 65, NULL, NULL),
(48, 'ZAKA', 55000.00, '2026-03-15', 'ZAKA-2026-0047', 'Monthly tithe - March', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 69, NULL, NULL),
(49, 'ZAKA', 65000.00, '2026-03-15', 'ZAKA-2026-0048', 'Monthly tithe - March', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 71, NULL, NULL),
(50, 'ZAKA', 50000.00, '2026-03-15', 'ZAKA-2026-0049', 'Monthly tithe - March', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 74, NULL, NULL),
(51, 'ZAKA', 95000.00, '2026-03-15', 'ZAKA-2026-0050', 'Monthly tithe - March', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 77, NULL, NULL),
(52, 'ZAKA', 110000.00, '2026-03-15', 'ZAKA-2026-0051', 'Monthly tithe - March', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 82, NULL, NULL),
(53, 'ZAKA', 88000.00, '2026-03-15', 'ZAKA-2026-0052', 'Monthly tithe - March', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 86, NULL, NULL),
(54, 'ZAKA', 70000.00, '2026-03-15', 'ZAKA-2026-0053', 'Monthly tithe - March', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 91, NULL, NULL),
(55, 'ZAKA', 150000.00, '2026-03-15', 'ZAKA-2026-0054', 'Monthly tithe - March', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 97, NULL, NULL),
(56, 'ZAKA', 100000.00, '2026-04-15', 'ZAKA-2026-0055', 'Monthly tithe - April', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 35, NULL, NULL),
(57, 'ZAKA', 80000.00, '2026-04-15', 'ZAKA-2026-0056', 'Monthly tithe - April', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 36, NULL, NULL),
(58, 'ZAKA', 50000.00, '2026-04-15', 'ZAKA-2026-0057', 'Monthly tithe - April', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 40, NULL, NULL),
(59, 'ZAKA', 70000.00, '2026-04-15', 'ZAKA-2026-0058', 'Monthly tithe - April', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 48, NULL, NULL),
(60, 'ZAKA', 120000.00, '2026-04-15', 'ZAKA-2026-0059', 'Monthly tithe - April', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 51, NULL, NULL),
(61, 'ZAKA', 90000.00, '2026-04-15', 'ZAKA-2026-0060', 'Monthly tithe - April', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 56, NULL, NULL),
(62, 'ZAKA', 75000.00, '2026-04-15', 'ZAKA-2026-0061', 'Monthly tithe - April', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 61, NULL, NULL),
(63, 'ZAKA', 85000.00, '2026-04-15', 'ZAKA-2026-0062', 'Monthly tithe - April', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 65, NULL, NULL),
(64, 'ZAKA', 55000.00, '2026-04-15', 'ZAKA-2026-0063', 'Monthly tithe - April', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 69, NULL, NULL),
(65, 'ZAKA', 65000.00, '2026-04-15', 'ZAKA-2026-0064', 'Monthly tithe - April', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 71, NULL, NULL),
(66, 'ZAKA', 50000.00, '2026-04-15', 'ZAKA-2026-0065', 'Monthly tithe - April', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 74, NULL, NULL),
(67, 'ZAKA', 95000.00, '2026-04-15', 'ZAKA-2026-0066', 'Monthly tithe - April', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 77, NULL, NULL),
(68, 'ZAKA', 110000.00, '2026-04-15', 'ZAKA-2026-0067', 'Monthly tithe - April', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 82, NULL, NULL),
(69, 'ZAKA', 88000.00, '2026-04-15', 'ZAKA-2026-0068', 'Monthly tithe - April', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 86, NULL, NULL),
(70, 'ZAKA', 70000.00, '2026-04-15', 'ZAKA-2026-0069', 'Monthly tithe - April', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 91, NULL, NULL),
(71, 'ZAKA', 150000.00, '2026-04-15', 'ZAKA-2026-0070', 'Monthly tithe - April', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 97, NULL, NULL),
(72, 'ZAKA', 100000.00, '2026-05-15', 'ZAKA-2026-0071', 'Monthly tithe - May', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 35, NULL, NULL),
(73, 'ZAKA', 80000.00, '2026-05-15', 'ZAKA-2026-0072', 'Monthly tithe - May', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 36, NULL, NULL),
(74, 'ZAKA', 50000.00, '2026-05-15', 'ZAKA-2026-0073', 'Monthly tithe - May', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 40, NULL, NULL),
(75, 'ZAKA', 70000.00, '2026-05-15', 'ZAKA-2026-0074', 'Monthly tithe - May', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 48, NULL, NULL),
(76, 'ZAKA', 120000.00, '2026-05-15', 'ZAKA-2026-0075', 'Monthly tithe - May', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 51, NULL, NULL),
(77, 'ZAKA', 90000.00, '2026-05-15', 'ZAKA-2026-0076', 'Monthly tithe - May', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 56, NULL, NULL),
(78, 'ZAKA', 75000.00, '2026-05-15', 'ZAKA-2026-0077', 'Monthly tithe - May', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 61, NULL, NULL),
(79, 'ZAKA', 85000.00, '2026-05-15', 'ZAKA-2026-0078', 'Monthly tithe - May', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 65, NULL, NULL),
(80, 'ZAKA', 55000.00, '2026-05-15', 'ZAKA-2026-0079', 'Monthly tithe - May', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 69, NULL, NULL),
(81, 'ZAKA', 65000.00, '2026-05-15', 'ZAKA-2026-0080', 'Monthly tithe - May', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 71, NULL, NULL),
(82, 'ZAKA', 50000.00, '2026-05-15', 'ZAKA-2026-0081', 'Monthly tithe - May', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 74, NULL, NULL),
(83, 'ZAKA', 95000.00, '2026-05-15', 'ZAKA-2026-0082', 'Monthly tithe - May', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 77, NULL, NULL),
(84, 'ZAKA', 110000.00, '2026-05-15', 'ZAKA-2026-0083', 'Monthly tithe - May', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 82, NULL, NULL),
(85, 'ZAKA', 88000.00, '2026-05-15', 'ZAKA-2026-0084', 'Monthly tithe - May', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 86, NULL, NULL),
(86, 'ZAKA', 70000.00, '2026-05-15', 'ZAKA-2026-0085', 'Monthly tithe - May', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 91, NULL, NULL),
(87, 'ZAKA', 150000.00, '2026-05-15', 'ZAKA-2026-0086', 'Monthly tithe - May', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 97, NULL, NULL),
(88, 'ZAKA', 100000.00, '2026-06-15', 'ZAKA-2026-0087', 'Monthly tithe - June', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 35, NULL, NULL),
(89, 'ZAKA', 80000.00, '2026-06-15', 'ZAKA-2026-0088', 'Monthly tithe - June', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 36, NULL, NULL),
(90, 'ZAKA', 50000.00, '2026-06-15', 'ZAKA-2026-0089', 'Monthly tithe - June', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 40, NULL, NULL),
(91, 'ZAKA', 70000.00, '2026-06-15', 'ZAKA-2026-0090', 'Monthly tithe - June', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 48, NULL, NULL),
(92, 'ZAKA', 120000.00, '2026-06-15', 'ZAKA-2026-0091', 'Monthly tithe - June', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 51, NULL, NULL),
(93, 'ZAKA', 90000.00, '2026-06-15', 'ZAKA-2026-0092', 'Monthly tithe - June', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 56, NULL, NULL),
(94, 'ZAKA', 75000.00, '2026-06-15', 'ZAKA-2026-0093', 'Monthly tithe - June', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 61, NULL, NULL),
(95, 'ZAKA', 85000.00, '2026-06-15', 'ZAKA-2026-0094', 'Monthly tithe - June', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 65, NULL, NULL),
(96, 'ZAKA', 55000.00, '2026-06-15', 'ZAKA-2026-0095', 'Monthly tithe - June', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 69, NULL, NULL),
(97, 'ZAKA', 65000.00, '2026-06-15', 'ZAKA-2026-0096', 'Monthly tithe - June', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 71, NULL, NULL),
(98, 'ZAKA', 50000.00, '2026-06-15', 'ZAKA-2026-0097', 'Monthly tithe - June', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 74, NULL, NULL),
(99, 'ZAKA', 95000.00, '2026-06-15', 'ZAKA-2026-0098', 'Monthly tithe - June', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 77, NULL, NULL),
(100, 'ZAKA', 110000.00, '2026-06-15', 'ZAKA-2026-0099', 'Monthly tithe - June', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 82, NULL, NULL),
(101, 'ZAKA', 88000.00, '2026-06-15', 'ZAKA-2026-0100', 'Monthly tithe - June', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 86, NULL, NULL),
(102, 'ZAKA', 70000.00, '2026-06-15', 'ZAKA-2026-0101', 'Monthly tithe - June', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 91, NULL, NULL),
(103, 'ZAKA', 150000.00, '2026-06-15', 'ZAKA-2026-0102', 'Monthly tithe - June', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 97, NULL, NULL),
(104, 'SADAKA', 50000.00, '2026-01-05', 'SADA-2026-0001', 'Sunday offering - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 35, NULL, NULL),
(105, 'SADAKA', 40000.00, '2026-01-05', 'SADA-2026-0002', 'Sunday offering - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 36, NULL, NULL),
(106, 'SADAKA', 25000.00, '2026-01-05', 'SADA-2026-0003', 'Sunday offering - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 40, NULL, NULL),
(107, 'SADAKA', 35000.00, '2026-01-05', 'SADA-2026-0004', 'Sunday offering - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 48, NULL, NULL),
(108, 'SADAKA', 60000.00, '2026-01-05', 'SADA-2026-0005', 'Sunday offering - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 51, NULL, NULL),
(109, 'SADAKA', 45000.00, '2026-01-05', 'SADA-2026-0006', 'Sunday offering - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 56, NULL, NULL),
(110, 'SADAKA', 40000.00, '2026-01-05', 'SADA-2026-0007', 'Sunday offering - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 61, NULL, NULL),
(111, 'SADAKA', 42000.00, '2026-01-05', 'SADA-2026-0008', 'Sunday offering - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 65, NULL, NULL),
(112, 'SADAKA', 28000.00, '2026-01-05', 'SADA-2026-0009', 'Sunday offering - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 69, NULL, NULL),
(113, 'SADAKA', 32000.00, '2026-01-05', 'SADA-2026-0010', 'Sunday offering - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 71, NULL, NULL),
(114, 'SADAKA', 25000.00, '2026-01-05', 'SADA-2026-0011', 'Sunday offering - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 74, NULL, NULL),
(115, 'SADAKA', 48000.00, '2026-01-05', 'SADA-2026-0012', 'Sunday offering - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 77, NULL, NULL),
(116, 'SADAKA', 55000.00, '2026-01-05', 'SADA-2026-0013', 'Sunday offering - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 82, NULL, NULL),
(117, 'SADAKA', 44000.00, '2026-01-05', 'SADA-2026-0014', 'Sunday offering - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 86, NULL, NULL),
(118, 'SADAKA', 35000.00, '2026-01-05', 'SADA-2026-0015', 'Sunday offering - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 91, NULL, NULL),
(119, 'SADAKA', 75000.00, '2026-01-05', 'SADA-2026-0016', 'Sunday offering - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 97, NULL, NULL),
(120, 'SADAKA', 50000.00, '2026-02-01', 'SADA-2026-0017', 'Sunday offering - February', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 35, NULL, NULL),
(121, 'SADAKA', 25000.00, '2026-02-01', 'SADA-2026-0018', 'Sunday offering - February', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 40, NULL, NULL),
(122, 'SADAKA', 35000.00, '2026-02-01', 'SADA-2026-0019', 'Sunday offering - February', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 48, NULL, NULL),
(123, 'SADAKA', 60000.00, '2026-02-01', 'SADA-2026-0020', 'Sunday offering - February', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 51, NULL, NULL),
(124, 'SADAKA', 45000.00, '2026-02-01', 'SADA-2026-0021', 'Sunday offering - February', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 56, NULL, NULL),
(125, 'SADAKA', 40000.00, '2026-02-01', 'SADA-2026-0022', 'Sunday offering - February', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 61, NULL, NULL),
(126, 'SADAKA', 42000.00, '2026-02-01', 'SADA-2026-0023', 'Sunday offering - February', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 65, NULL, NULL),
(127, 'SADAKA', 48000.00, '2026-02-01', 'SADA-2026-0024', 'Sunday offering - February', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 77, NULL, NULL),
(128, 'SADAKA', 55000.00, '2026-02-01', 'SADA-2026-0025', 'Sunday offering - February', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 82, NULL, NULL),
(129, 'SADAKA', 44000.00, '2026-02-01', 'SADA-2026-0026', 'Sunday offering - February', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 86, NULL, NULL),
(130, 'SADAKA', 75000.00, '2026-02-01', 'SADA-2026-0027', 'Sunday offering - February', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 97, NULL, NULL),
(131, 'SADAKA', 50000.00, '2026-03-01', 'SADA-2026-0028', 'Sunday offering - March', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 35, NULL, NULL),
(132, 'SADAKA', 25000.00, '2026-03-01', 'SADA-2026-0029', 'Sunday offering - March', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 40, NULL, NULL),
(133, 'SADAKA', 35000.00, '2026-03-01', 'SADA-2026-0030', 'Sunday offering - March', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 48, NULL, NULL),
(134, 'SADAKA', 60000.00, '2026-03-01', 'SADA-2026-0031', 'Sunday offering - March', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 51, NULL, NULL),
(135, 'SADAKA', 45000.00, '2026-03-01', 'SADA-2026-0032', 'Sunday offering - March', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 56, NULL, NULL),
(136, 'SADAKA', 40000.00, '2026-03-01', 'SADA-2026-0033', 'Sunday offering - March', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 61, NULL, NULL),
(137, 'SADAKA', 42000.00, '2026-03-01', 'SADA-2026-0034', 'Sunday offering - March', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 65, NULL, NULL),
(138, 'SADAKA', 48000.00, '2026-03-01', 'SADA-2026-0035', 'Sunday offering - March', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 77, NULL, NULL),
(139, 'SADAKA', 55000.00, '2026-03-01', 'SADA-2026-0036', 'Sunday offering - March', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 82, NULL, NULL),
(140, 'SADAKA', 44000.00, '2026-03-01', 'SADA-2026-0037', 'Sunday offering - March', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 86, NULL, NULL),
(141, 'SADAKA', 75000.00, '2026-03-01', 'SADA-2026-0038', 'Sunday offering - March', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 97, NULL, NULL),
(142, 'MAVUNO', 200000.00, '2026-06-20', 'MAVU-2026-0001', 'Harvest offering - June', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 35, NULL, NULL),
(143, 'MAVUNO', 150000.00, '2026-06-20', 'MAVU-2026-0002', 'Harvest offering - June', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 36, NULL, NULL),
(144, 'MAVUNO', 100000.00, '2026-06-20', 'MAVU-2026-0003', 'Harvest offering - June', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 40, NULL, NULL),
(145, 'MAVUNO', 180000.00, '2026-06-20', 'MAVU-2026-0004', 'Harvest offering - June', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 48, NULL, NULL),
(146, 'MAVUNO', 250000.00, '2026-06-20', 'MAVU-2026-0005', 'Harvest offering - June', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 51, NULL, NULL),
(147, 'MAVUNO', 160000.00, '2026-06-20', 'MAVU-2026-0006', 'Harvest offering - June', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 56, NULL, NULL),
(148, 'MAVUNO', 140000.00, '2026-06-20', 'MAVU-2026-0007', 'Harvest offering - June', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 61, NULL, NULL),
(149, 'MAVUNO', 170000.00, '2026-06-20', 'MAVUNO-2026-0008', 'Harvest offering - June', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 65, NULL, NULL),
(150, 'MAVUNO', 90000.00, '2026-06-20', 'MAVU-2026-0009', 'Harvest offering - June', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 69, NULL, NULL),
(151, 'MAVUNO', 120000.00, '2026-06-20', 'MAVU-2026-0010', 'Harvest offering - June', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 71, NULL, NULL),
(152, 'MAVUNO', 80000.00, '2026-06-20', 'MAVU-2026-0011', 'Harvest offering - June', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 74, NULL, NULL),
(153, 'MAVUNO', 200000.00, '2026-06-20', 'MAVU-2026-0012', 'Harvest offering - June', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 77, NULL, NULL),
(154, 'MAVUNO', 300000.00, '2026-06-20', 'MAVU-2026-0013', 'Harvest offering - June', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 82, NULL, NULL),
(155, 'MAVUNO', 190000.00, '2026-06-20', 'MAVU-2026-0014', 'Harvest offering - June', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 86, NULL, NULL),
(156, 'MAVUNO', 130000.00, '2026-06-20', 'MAVU-2026-0015', 'Harvest offering - June', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 91, NULL, NULL),
(157, 'MAVUNO', 400000.00, '2026-06-20', 'MAVU-2026-0016', 'Harvest offering - June', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 97, NULL, NULL),
(158, 'MAVUNO', 75000.00, '2026-06-20', 'MAVU-2026-0017', 'Harvest offering - June', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 99, NULL, NULL),
(159, 'MAVUNO', 110000.00, '2026-06-20', 'MAVU-2026-0018', 'Harvest offering - June', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 100, NULL, NULL),
(160, 'MAVUNO', 85000.00, '2026-06-20', 'MAVU-2026-0019', 'Harvest offering - June', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 112, NULL, NULL),
(161, 'MAVUNO', 95000.00, '2026-06-20', 'MAVU-2026-0020', 'Harvest offering - June', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 113, NULL, NULL),
(162, 'SADAKA_10', 10000.00, '2026-01-05', 'S10-2026-0001', '10% offering - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 35, NULL, NULL),
(163, 'SADAKA_10', 8000.00, '2026-01-05', 'S10-2026-0002', '10% offering - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 36, NULL, NULL),
(164, 'SADAKA_10', 5000.00, '2026-01-05', 'S10-2026-0003', '10% offering - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 40, NULL, NULL),
(165, 'SADAKA_10', 7000.00, '2026-01-05', 'S10-2026-0004', '10% offering - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 48, NULL, NULL),
(166, 'SADAKA_10', 12000.00, '2026-01-05', 'S10-2026-0005', '10% offering - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 51, NULL, NULL),
(167, 'SADAKA_10', 9000.00, '2026-01-05', 'S10-2026-0006', '10% offering - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 56, NULL, NULL),
(168, 'SADAKA_10', 7500.00, '2026-01-05', 'S10-2026-0007', '10% offering - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 61, NULL, NULL),
(169, 'SADAKA_10', 8500.00, '2026-01-05', 'S10-2026-0008', '10% offering - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 65, NULL, NULL),
(170, 'SADAKA_10', 5500.00, '2026-01-05', 'S10-2026-0009', '10% offering - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 69, NULL, NULL),
(171, 'SADAKA_10', 6500.00, '2026-01-05', 'S10-2026-0010', '10% offering - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 71, NULL, NULL),
(172, 'SADAKA_10', 5000.00, '2026-01-05', 'S10-2026-0011', '10% offering - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 74, NULL, NULL),
(173, 'SADAKA_10', 9500.00, '2026-01-05', 'S10-2026-0012', '10% offering - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 77, NULL, NULL),
(174, 'SADAKA_10', 11000.00, '2026-01-05', 'S10-2026-0013', '10% offering - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 82, NULL, NULL),
(175, 'SADAKA_10', 8800.00, '2026-01-05', 'S10-2026-0014', '10% offering - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 86, NULL, NULL),
(176, 'SADAKA_10', 7000.00, '2026-01-05', 'S10-2026-0015', '10% offering - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 91, NULL, NULL),
(177, 'SADAKA_10', 15000.00, '2026-01-05', 'S10-2026-0016', '10% offering - January', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 97, NULL, NULL),
(178, 'SADAKA_10', 10000.00, '2026-02-01', 'S10-2026-0017', '10% offering - February', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 35, NULL, NULL),
(179, 'SADAKA_10', 5000.00, '2026-02-01', 'S10-2026-0018', '10% offering - February', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 40, NULL, NULL),
(180, 'SADAKA_10', 7000.00, '2026-02-01', 'S10-2026-0019', '10% offering - February', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 48, NULL, NULL),
(181, 'SADAKA_10', 12000.00, '2026-02-01', 'S10-2026-0020', '10% offering - February', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 51, NULL, NULL),
(182, 'SADAKA_10', 9000.00, '2026-02-01', 'S10-2026-0021', '10% offering - February', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 56, NULL, NULL),
(183, 'SADAKA_10', 7500.00, '2026-02-01', 'S10-2026-0022', '10% offering - February', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 61, NULL, NULL),
(184, 'SADAKA_10', 9500.00, '2026-02-01', 'S10-2026-0023', '10% offering - February', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 77, NULL, NULL),
(185, 'SADAKA_10', 11000.00, '2026-02-01', 'S10-2026-0024', '10% offering - February', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 82, NULL, NULL),
(186, 'SADAKA_10', 8800.00, '2026-02-01', 'S10-2026-0025', '10% offering - February', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 86, NULL, NULL),
(187, 'SADAKA_10', 15000.00, '2026-02-01', 'S10-2026-0026', '10% offering - February', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 97, NULL, NULL),
(188, 'SADAKA_10', 10000.00, '2026-03-01', 'S10-2026-0027', '10% offering - March', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 35, NULL, NULL),
(189, 'SADAKA_10', 5000.00, '2026-03-01', 'S10-2026-0028', '10% offering - March', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 40, NULL, NULL),
(190, 'SADAKA_10', 7000.00, '2026-03-01', 'S10-2026-0029', '10% offering - March', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 48, NULL, NULL),
(191, 'SADAKA_10', 12000.00, '2026-03-01', 'S10-2026-0030', '10% offering - March', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 51, NULL, NULL),
(192, 'SADAKA_10', 9000.00, '2026-03-01', 'S10-2026-0031', '10% offering - March', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 56, NULL, NULL),
(193, 'SADAKA_10', 7500.00, '2026-03-01', 'S10-2026-0032', '10% offering - March', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 61, NULL, NULL),
(194, 'SADAKA_10', 9500.00, '2026-03-01', 'S10-2026-0033', '10% offering - March', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 77, NULL, NULL),
(195, 'SADAKA_10', 11000.00, '2026-03-01', 'S10-2026-0034', '10% offering - March', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 82, NULL, NULL),
(196, 'SADAKA_10', 8800.00, '2026-03-01', 'S10-2026-0035', '10% offering - March', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 86, NULL, NULL),
(197, 'SADAKA_10', 15000.00, '2026-03-01', 'S10-2026-0036', '10% offering - March', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 97, NULL, NULL),
(198, 'ZAKA_SPECIAL', 50000.00, '2026-04-10', 'ZSP-2026-0001', 'Special tithe - Easter', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 35, NULL, NULL),
(199, 'ZAKA_SPECIAL', 40000.00, '2026-04-10', 'ZSP-2026-0002', 'Special tithe - Easter', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 36, NULL, NULL),
(200, 'ZAKA_SPECIAL', 25000.00, '2026-04-10', 'ZSP-2026-0003', 'Special tithe - Easter', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 40, NULL, NULL),
(201, 'ZAKA_SPECIAL', 35000.00, '2026-04-10', 'ZSP-2026-0004', 'Special tithe - Easter', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 48, NULL, NULL),
(202, 'ZAKA_SPECIAL', 60000.00, '2026-04-10', 'ZSP-2026-0005', 'Special tithe - Easter', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 51, NULL, NULL),
(203, 'ZAKA_SPECIAL', 45000.00, '2026-04-10', 'ZSP-2026-0006', 'Special tithe - Easter', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 56, NULL, NULL),
(204, 'ZAKA_SPECIAL', 40000.00, '2026-04-10', 'ZSP-2026-0007', 'Special tithe - Easter', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 61, NULL, NULL),
(205, 'ZAKA_SPECIAL', 42000.00, '2026-04-10', 'ZSP-2026-0008', 'Special tithe - Easter', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 65, NULL, NULL),
(206, 'ZAKA_SPECIAL', 28000.00, '2026-04-10', 'ZSP-2026-0009', 'Special tithe - Easter', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 69, NULL, NULL),
(207, 'ZAKA_SPECIAL', 32000.00, '2026-04-10', 'ZSP-2026-0010', 'Special tithe - Easter', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 71, NULL, NULL),
(208, 'ZAKA_SPECIAL', 25000.00, '2026-04-10', 'ZSP-2026-0011', 'Special tithe - Easter', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 74, NULL, NULL),
(209, 'ZAKA_SPECIAL', 48000.00, '2026-04-10', 'ZSP-2026-0012', 'Special tithe - Easter', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 77, NULL, NULL),
(210, 'ZAKA_SPECIAL', 55000.00, '2026-04-10', 'ZSP-2026-0013', 'Special tithe - Easter', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 82, NULL, NULL),
(211, 'ZAKA_SPECIAL', 44000.00, '2026-04-10', 'ZSP-2026-0014', 'Special tithe - Easter', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 86, NULL, NULL),
(212, 'ZAKA_SPECIAL', 35000.00, '2026-04-10', 'ZSP-2026-0015', 'Special tithe - Easter', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 91, NULL, NULL),
(213, 'ZAKA_SPECIAL', 75000.00, '2026-04-10', 'ZSP-2026-0016', 'Special tithe - Easter', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 97, NULL, NULL),
(214, 'ZAKA_SPECIAL', 60000.00, '2026-12-20', 'ZSP-2026-0017', 'Special tithe - Christmas', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 35, NULL, NULL),
(215, 'ZAKA_SPECIAL', 30000.00, '2026-12-20', 'ZSP-2026-0018', 'Special tithe - Christmas', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 40, NULL, NULL),
(216, 'ZAKA_SPECIAL', 40000.00, '2026-12-20', 'ZSP-2026-0019', 'Special tithe - Christmas', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 48, NULL, NULL),
(217, 'ZAKA_SPECIAL', 70000.00, '2026-12-20', 'ZSP-2026-0020', 'Special tithe - Christmas', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 51, NULL, NULL),
(218, 'ZAKA_SPECIAL', 50000.00, '2026-12-20', 'ZSP-2026-0021', 'Special tithe - Christmas', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 56, NULL, NULL),
(219, 'ZAKA_SPECIAL', 45000.00, '2026-12-20', 'ZSP-2026-0022', 'Special tithe - Christmas', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 61, NULL, NULL),
(220, 'ZAKA_SPECIAL', 55000.00, '2026-12-20', 'ZSP-2026-0023', 'Special tithe - Christmas', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 77, NULL, NULL),
(221, 'ZAKA_SPECIAL', 65000.00, '2026-12-20', 'ZSP-2026-0024', 'Special tithe - Christmas', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 82, NULL, NULL),
(222, 'ZAKA_SPECIAL', 50000.00, '2026-12-20', 'ZSP-2026-0025', 'Special tithe - Christmas', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 86, NULL, NULL),
(223, 'ZAKA_SPECIAL', 85000.00, '2026-12-20', 'ZSP-2026-0026', 'Special tithe - Christmas', '2026-07-03 15:13:47.000000', '2026-07-03 15:13:47.000000', 97, NULL, NULL),
(226, 'ADA_YA_UBATIZO', 2000.00, '2026-08-25', 'ADA_-2026-0002', '', '2026-08-25 10:47:35.000000', '2026-08-25 10:47:35.000000', 95, 3, NULL),
(227, 'ZAKA', 25000.00, '2026-08-29', 'ZAKA-2026-0103', '', '2026-08-29 07:50:11.000000', '2026-08-29 08:18:17.000000', 112, NULL, NULL),
(228, 'SADAKA', 1000.00, '2026-08-29', 'ZAKA-2026-0104', '', '2026-08-29 08:15:59.000000', '2026-08-29 08:17:58.000000', 112, NULL, NULL),
(239, 'ZAKA', 2000.00, '2026-08-29', 'ZAKA-2026-0105', '', '2026-08-29 11:07:28.000000', '2026-08-29 11:07:28.000000', 112, NULL, NULL),
(240, 'ZAKA', 2100.00, '2026-08-29', 'ZAKA-2026-0106', '', '2026-08-29 11:08:10.000000', '2026-08-29 11:08:10.000000', 65, NULL, NULL),
(241, 'ADA_YA_UBATIZO', 2000.00, '2026-08-29', 'ADA_-2026-0003', '', '2026-08-29 11:31:03.000000', '2026-08-29 11:31:03.000000', 113, NULL, NULL);

-- --------------------------------------------------------

--
-- Table structure for table `fedha_financialyear`
--

CREATE TABLE `fedha_financialyear` (
  `id` bigint(20) NOT NULL,
  `name` varchar(9) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `start_date` date NOT NULL,
  `end_date` date NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `fedha_financialyear`
--

INSERT INTO `fedha_financialyear` (`id`, `name`, `is_active`, `start_date`, `end_date`, `created_at`, `updated_at`) VALUES
(2, '2026/2027', 0, '2026-01-01', '2026-12-30', '2026-06-11 11:32:39.000000', '2026-06-28 09:10:19.000000'),
(3, '2028/2029', 0, '2026-06-01', '2026-06-27', '2026-06-11 11:33:29.000000', '2026-06-11 11:38:20.000000'),
(4, '2025/2026', 1, '2025-01-01', '2026-12-31', '2026-06-28 02:09:54.000000', '2026-06-28 02:09:54.000000'),
(5, '2024/2025', 0, '2024-01-01', '2025-12-31', '2026-06-28 02:09:54.000000', '2026-06-28 02:09:54.000000'),
(6, '2023/2024', 0, '2023-01-01', '2024-12-31', '2026-06-28 02:09:54.000000', '2026-06-28 02:09:54.000000'),
(7, '2029/2030', 0, '2026-08-02', '2026-12-30', '2026-08-20 21:10:36.000000', '2026-08-20 21:10:36.000000');

-- --------------------------------------------------------

--
-- Table structure for table `fedha_householdpledge`
--

CREATE TABLE `fedha_householdpledge` (
  `id` bigint(20) NOT NULL,
  `pledge_type` varchar(12) NOT NULL,
  `pledged_amount` decimal(12,2) NOT NULL,
  `notes` longtext NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `created_by_id` bigint(20) DEFAULT NULL,
  `financial_year_id` bigint(20) NOT NULL,
  `household_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `fedha_receiptsequence`
--

CREATE TABLE `fedha_receiptsequence` (
  `id` bigint(20) NOT NULL,
  `contribution_type` varchar(20) NOT NULL,
  `year` int(10) UNSIGNED NOT NULL,
  `last_number` int(10) UNSIGNED NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `fedha_receiptsequence`
--

INSERT INTO `fedha_receiptsequence` (`id`, `contribution_type`, `year`, `last_number`) VALUES
(1, 'ZAKA_SPECIAL', 2026, 26),
(2, 'SADAKA', 2026, 104),
(3, 'ZAKA', 2026, 106),
(4, 'ADA_YA_UBATIZO', 2026, 3),
(5, 'MAVUNO', 2026, 8),
(6, 'SADAKA_10', 2026, 36);

-- --------------------------------------------------------

--
-- Table structure for table `liturujia_sacrament`
--

CREATE TABLE `liturujia_sacrament` (
  `id` bigint(20) NOT NULL,
  `sacrament_type` varchar(20) NOT NULL,
  `date` date NOT NULL,
  `minister` varchar(200) NOT NULL,
  `certificate_number` varchar(50) NOT NULL,
  `remarks` longtext NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `member_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `liturujia_sacrament`
--

INSERT INTO `liturujia_sacrament` (`id`, `sacrament_type`, `date`, `minister`, `certificate_number`, `remarks`, `created_at`, `updated_at`, `member_id`) VALUES
(163, 'BAPTISM', '1970-07-20', 'Fr. Joseph Patrick Shayo', 'BAP-1970-001', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 35),
(164, 'BAPTISM', '1975-04-15', 'Fr. Godefroy Masengo', 'BAP-1975-002', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 36),
(165, 'BAPTISM', '2005-09-10', 'Fr. Joseph Patrick Shayo', 'BAP-2005-003', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 37),
(166, 'BAPTISM', '2008-03-20', 'Fr. Godefroy Masengo', 'BAP-2008-004', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 38),
(167, 'BAPTISM', '1975-04-15', 'Fr. Joseph Patrick Shayo', 'BAP-1975-005', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 39),
(168, 'BAPTISM', '1965-09-05', 'Fr. Godefroy Masengo', 'BAP-1965-006', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 40),
(169, 'BAPTISM', '1968-12-20', 'Fr. Joseph Patrick Shayo', 'BAP-1968-007', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 41),
(170, 'BAPTISM', '1995-05-15', 'Fr. Godefroy Masengo', 'BAP-1995-008', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 42),
(171, 'BAPTISM', '1997-12-25', 'Fr. Joseph Patrick Shayo', 'BAP-1997-009', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 43),
(172, 'BAPTISM', '1993-07-10', 'Fr. Godefroy Masengo', 'BAP-1993-010', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 44),
(173, 'BAPTISM', '1995-10-01', 'Fr. Joseph Patrick Shayo', 'BAP-1995-011', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 45),
(174, 'BAPTISM', '2003-02-10', 'Fr. Godefroy Masengo', 'BAP-2003-012', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 46),
(175, 'BAPTISM', '2001-06-15', 'Fr. Joseph Patrick Shayo', 'BAP-2001-013', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 47),
(176, 'BAPTISM', '1980-08-15', 'Fr. Godefroy Masengo', 'BAP-1980-014', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 48),
(177, 'BAPTISM', '1982-12-10', 'Fr. Joseph Patrick Shayo', 'BAP-1982-015', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 49),
(178, 'BAPTISM', '2000-12-20', 'Fr. Godefroy Masengo', 'BAP-2000-016', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 50),
(179, 'BAPTISM', '1978-12-05', 'Fr. Joseph Patrick Shayo', 'BAP-1978-017', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 51),
(180, 'BAPTISM', '2007-06-10', 'Fr. Godefroy Masengo', 'BAP-2007-018', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 52),
(181, 'BAPTISM', '2008-10-15', 'Fr. Joseph Patrick Shayo', 'BAP-2008-019', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 53),
(182, 'BAPTISM', '2006-12-01', 'Fr. Godefroy Masengo', 'BAP-2006-020', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 54),
(183, 'BAPTISM', '2005-09-10', 'Fr. Joseph Patrick Shayo', 'BAP-2005-021', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 55),
(184, 'BAPTISM', '1972-10-10', 'Fr. Godefroy Masengo', 'BAP-1972-022', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 56),
(185, 'BAPTISM', '1970-02-15', 'Fr. Joseph Patrick Shayo', 'BAP-1970-023', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 57),
(186, 'BAPTISM', '2006-04-10', 'Fr. Godefroy Masengo', 'BAP-2006-024', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 58),
(187, 'BAPTISM', '2009-08-20', 'Fr. Joseph Patrick Shayo', 'BAP-2009-025', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 59),
(188, 'BAPTISM', '2004-05-15', 'Fr. Godefroy Masengo', 'BAP-2004-026', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 60),
(189, 'BAPTISM', '1970-06-10', 'Fr. Joseph Patrick Shayo', 'BAP-1970-027', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 61),
(190, 'BAPTISM', '1972-09-05', 'Fr. Godefroy Masengo', 'BAP-1972-028', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 62),
(191, 'BAPTISM', '2002-07-20', 'Fr. Joseph Patrick Shayo', 'BAP-2002-029', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 63),
(192, 'BAPTISM', '2003-11-10', 'Fr. Godefroy Masengo', 'BAP-2003-030', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 64),
(193, 'BAPTISM', '1968-03-10', 'Fr. Joseph Patrick Shayo', 'BAP-1968-031', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 65),
(194, 'BAPTISM', '1970-08-05', 'Fr. Godefroy Masengo', 'BAP-1970-032', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 66),
(195, 'BAPTISM', '1995-04-05', 'Fr. Joseph Patrick Shayo', 'BAP-1995-033', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 67),
(196, 'BAPTISM', '1998-10-10', 'Fr. Godefroy Masengo', 'BAP-1998-034', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 68),
(197, 'BAPTISM', '1973-08-05', 'Fr. Joseph Patrick Shayo', 'BAP-1973-035', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 69),
(199, 'BAPTISM', '1975-11-10', 'Fr. Joseph Patrick Shayo', 'BAP-1975-037', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 71),
(200, 'BAPTISM', '1977-06-15', 'Fr. Godefroy Masengo', 'BAP-1977-038', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 72),
(201, 'BAPTISM', '2005-12-20', 'Fr. Joseph Patrick Shayo', 'BAP-2005-039', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 73),
(202, 'BAPTISM', '1980-05-10', 'Fr. Godefroy Masengo', 'BAP-1980-040', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 74),
(203, 'BAPTISM', '1978-09-05', 'Fr. Joseph Patrick Shayo', 'BAP-1978-041', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 75),
(204, 'BAPTISM', '2004-07-15', 'Fr. Godefroy Masengo', 'BAP-2004-042', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 76),
(205, 'BAPTISM', '1969-07-05', 'Fr. Joseph Patrick Shayo', 'BAP-1969-043', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 77),
(206, 'BAPTISM', '1971-11-10', 'Fr. Godefroy Masengo', 'BAP-1971-044', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 78),
(207, 'BAPTISM', '1998-04-15', 'Fr. Joseph Patrick Shayo', 'BAP-1998-045', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 79),
(208, 'BAPTISM', '2000-08-05', 'Fr. Godefroy Masengo', 'BAP-2000-046', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 80),
(209, 'BAPTISM', '2002-12-10', 'Fr. Joseph Patrick Shayo', 'BAP-2002-047', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 81),
(210, 'BAPTISM', '1982-04-15', 'Fr. Godefroy Masengo', 'BAP-1982-048', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 82),
(211, 'BAPTISM', '1984-08-10', 'Fr. Joseph Patrick Shayo', 'BAP-1984-049', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 83),
(212, 'BAPTISM', '2006-10-01', 'Fr. Godefroy Masengo', 'BAP-2006-050', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 84),
(213, 'BAPTISM', '2009-01-15', 'Fr. Joseph Patrick Shayo', 'BAP-2009-051', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 85),
(214, 'BAPTISM', '1975-12-05', 'Fr. Godefroy Masengo', 'BAP-1975-052', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 86),
(215, 'BAPTISM', '1977-04-10', 'Fr. Joseph Patrick Shayo', 'BAP-1977-053', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 87),
(216, 'BAPTISM', '2005-07-20', 'Fr. Godefroy Masengo', 'BAP-2005-054', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 88),
(217, 'BAPTISM', '2007-10-10', 'Fr. Joseph Patrick Shayo', 'BAP-2007-055', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 89),
(218, 'BAPTISM', '2009-12-20', 'Fr. Godefroy Masengo', 'BAP-2009-056', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 90),
(219, 'BAPTISM', '1975-06-05', 'Fr. Joseph Patrick Shayo', 'BAP-1975-057', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 91),
(220, 'BAPTISM', '1977-10-15', 'Fr. Godefroy Masengo', 'BAP-1977-058', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 92),
(221, 'BAPTISM', '2004-03-15', 'Fr. Joseph Patrick Shayo', 'BAP-2004-059', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 93),
(222, 'BAPTISM', '2006-08-10', 'Fr. Godefroy Masengo', 'BAP-2006-060', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 94),
(223, 'BAPTISM', '2008-11-20', 'Fr. Joseph Patrick Shayo', 'BAP-2008-061', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 95),
(224, 'BAPTISM', '2010-05-15', 'Fr. Godefroy Masengo', 'BAP-2010-062', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 96),
(225, 'BAPTISM', '1975-02-10', 'Fr. Joseph Patrick Shayo', 'BAP-1975-063', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 97),
(226, 'BAPTISM', '1968-12-10', 'Fr. Godefroy Masengo', 'BAP-1968-064', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 98),
(227, 'BAPTISM', '1965-07-05', 'Fr. Joseph Patrick Shayo', 'BAP-1965-065', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 99),
(228, 'BAPTISM', '1970-05-10', 'Fr. Godefroy Masengo', 'BAP-1970-066', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 100),
(229, 'BAPTISM', '1967-12-01', 'Fr. Joseph Patrick Shayo', 'BAP-1967-067', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 101),
(230, 'BAPTISM', '1969-08-15', 'Fr. Godefroy Masengo', 'BAP-1969-068', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 102),
(231, 'BAPTISM', '1972-10-05', 'Fr. Joseph Patrick Shayo', 'BAP-1972-069', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 103),
(232, 'BAPTISM', '1974-04-10', 'Fr. Godefroy Masengo', 'BAP-1974-070', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 104),
(233, 'BAPTISM', '1978-08-05', 'Fr. Joseph Patrick Shayo', 'BAP-1978-071', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 105),
(234, 'BAPTISM', '1976-12-20', 'Fr. Godefroy Masengo', 'BAP-1976-072', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 106),
(235, 'BAPTISM', '1980-09-05', 'Fr. Joseph Patrick Shayo', 'BAP-1980-073', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 107),
(236, 'BAPTISM', '1982-05-10', 'Fr. Godefroy Masengo', 'BAP-1982-074', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 108),
(237, 'BAPTISM', '1985-10-10', 'Fr. Joseph Patrick Shayo', 'BAP-1985-075', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 109),
(238, 'BAPTISM', '1987-07-15', 'Fr. Godefroy Masengo', 'BAP-1987-076', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 110),
(239, 'BAPTISM', '1983-04-05', 'Fr. Joseph Patrick Shayo', 'BAP-1983-077', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 111),
(240, 'BAPTISM', '1965-06-15', 'Fr. Godefroy Masengo', 'BAP-1965-078', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 112),
(241, 'BAPTISM', '1970-12-10', 'Fr. Joseph Patrick Shayo', 'BAP-1970-079', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 113),
(242, 'BAPTISM', '1973-03-15', 'Fr. Godefroy Masengo', 'BAP-1973-080', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 114),
(243, 'BAPTISM', '1975-09-10', 'Fr. Joseph Patrick Shayo', 'BAP-1975-081', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 115),
(244, 'BAPTISM', '1977-12-20', 'Fr. Godefroy Masengo', 'BAP-1977-082', 'Baptized as infant', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 116),
(245, 'FIRST_COMMUNION', '1980-06-15', 'Fr. Joseph Patrick Shayo', 'FC-1980-001', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 35),
(246, 'FIRST_COMMUNION', '1985-04-20', 'Fr. Godefroy Masengo', 'FC-1985-002', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 36),
(247, 'FIRST_COMMUNION', '1975-09-10', 'Fr. Joseph Patrick Shayo', 'FC-1975-003', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 40),
(248, 'FIRST_COMMUNION', '1978-12-25', 'Fr. Godefroy Masengo', 'FC-1978-004', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 41),
(249, 'FIRST_COMMUNION', '2005-05-20', 'Fr. Joseph Patrick Shayo', 'FC-2005-005', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 42),
(250, 'FIRST_COMMUNION', '2003-07-15', 'Fr. Godefroy Masengo', 'FC-2003-006', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 44),
(251, 'FIRST_COMMUNION', '2005-10-05', 'Fr. Joseph Patrick Shayo', 'FC-2005-007', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 45),
(252, 'FIRST_COMMUNION', '1990-08-20', 'Fr. Godefroy Masengo', 'FC-1990-008', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 48),
(253, 'FIRST_COMMUNION', '1992-12-15', 'Fr. Joseph Patrick Shayo', 'FC-1992-009', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 49),
(254, 'FIRST_COMMUNION', '1988-12-10', 'Fr. Godefroy Masengo', 'FC-1988-010', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 51),
(255, 'FIRST_COMMUNION', '1982-10-15', 'Fr. Joseph Patrick Shayo', 'FC-1982-011', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 56),
(256, 'FIRST_COMMUNION', '1980-02-20', 'Fr. Godefroy Masengo', 'FC-1980-012', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 57),
(257, 'FIRST_COMMUNION', '1980-06-15', 'Fr. Joseph Patrick Shayo', 'FC-1980-013', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 61),
(258, 'FIRST_COMMUNION', '1982-09-10', 'Fr. Godefroy Masengo', 'FC-1982-014', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 62),
(259, 'FIRST_COMMUNION', '1978-03-15', 'Fr. Joseph Patrick Shayo', 'FC-1978-015', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 65),
(260, 'FIRST_COMMUNION', '1980-08-10', 'Fr. Godefroy Masengo', 'FC-1980-016', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 66),
(261, 'FIRST_COMMUNION', '2005-04-10', 'Fr. Joseph Patrick Shayo', 'FC-2005-017', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 67),
(262, 'FIRST_COMMUNION', '1983-08-10', 'Fr. Godefroy Masengo', 'FC-1983-018', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 69),
(263, 'FIRST_COMMUNION', '1985-11-15', 'Fr. Joseph Patrick Shayo', 'FC-1985-019', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 71),
(264, 'FIRST_COMMUNION', '1987-06-20', 'Fr. Godefroy Masengo', 'FC-1987-020', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 72),
(265, 'FIRST_COMMUNION', '1990-05-15', 'Fr. Joseph Patrick Shayo', 'FC-1990-021', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 74),
(266, 'FIRST_COMMUNION', '1988-09-10', 'Fr. Godefroy Masengo', 'FC-1988-022', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 75),
(267, 'FIRST_COMMUNION', '1979-07-10', 'Fr. Joseph Patrick Shayo', 'FC-1979-023', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 77),
(268, 'FIRST_COMMUNION', '1981-11-15', 'Fr. Godefroy Masengo', 'FC-1981-024', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 78),
(269, 'FIRST_COMMUNION', '2008-04-20', 'Fr. Joseph Patrick Shayo', 'FC-2008-025', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 79),
(270, 'FIRST_COMMUNION', '1992-04-20', 'Fr. Godefroy Masengo', 'FC-1992-026', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 82),
(271, 'FIRST_COMMUNION', '1994-08-15', 'Fr. Joseph Patrick Shayo', 'FC-1994-027', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 83),
(272, 'FIRST_COMMUNION', '1985-12-10', 'Fr. Godefroy Masengo', 'FC-1985-028', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 86),
(273, 'FIRST_COMMUNION', '1987-04-15', 'Fr. Joseph Patrick Shayo', 'FC-1987-029', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 87),
(274, 'FIRST_COMMUNION', '1985-06-10', 'Fr. Godefroy Masengo', 'FC-1985-030', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 91),
(275, 'FIRST_COMMUNION', '1987-10-20', 'Fr. Joseph Patrick Shayo', 'FC-1987-031', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 92),
(276, 'FIRST_COMMUNION', '1985-02-15', 'Fr. Godefroy Masengo', 'FC-1985-032', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 97),
(277, 'FIRST_COMMUNION', '1978-12-15', 'Fr. Joseph Patrick Shayo', 'FC-1978-033', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 98),
(278, 'FIRST_COMMUNION', '1975-07-10', 'Fr. Godefroy Masengo', 'FC-1975-034', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 99),
(279, 'FIRST_COMMUNION', '1980-05-15', 'Fr. Joseph Patrick Shayo', 'FC-1980-035', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 100),
(280, 'FIRST_COMMUNION', '1977-12-05', 'Fr. Godefroy Masengo', 'FC-1977-036', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 101),
(281, 'FIRST_COMMUNION', '1979-08-20', 'Fr. Joseph Patrick Shayo', 'FC-1979-037', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 102),
(282, 'FIRST_COMMUNION', '1982-10-10', 'Fr. Godefroy Masengo', 'FC-1982-038', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 103),
(283, 'FIRST_COMMUNION', '1984-04-15', 'Fr. Joseph Patrick Shayo', 'FC-1984-039', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 104),
(284, 'FIRST_COMMUNION', '1988-08-10', 'Fr. Godefroy Masengo', 'FC-1988-040', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 105),
(285, 'FIRST_COMMUNION', '1986-12-25', 'Fr. Joseph Patrick Shayo', 'FC-1986-041', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 106),
(286, 'FIRST_COMMUNION', '1990-09-10', 'Fr. Godefroy Masengo', 'FC-1990-042', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 107),
(287, 'FIRST_COMMUNION', '1992-05-15', 'Fr. Joseph Patrick Shayo', 'FC-1992-043', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 108),
(288, 'FIRST_COMMUNION', '1995-10-15', 'Fr. Godefroy Masengo', 'FC-1995-044', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 109),
(289, 'FIRST_COMMUNION', '1997-07-20', 'Fr. Joseph Patrick Shayo', 'FC-1997-045', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 110),
(290, 'FIRST_COMMUNION', '1993-04-10', 'Fr. Godefroy Masengo', 'FC-1993-046', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 111),
(291, 'FIRST_COMMUNION', '1975-06-20', 'Fr. Joseph Patrick Shayo', 'FC-1975-047', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 112),
(292, 'FIRST_COMMUNION', '1980-12-15', 'Fr. Godefroy Masengo', 'FC-1980-048', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 113),
(293, 'FIRST_COMMUNION', '1983-03-20', 'Fr. Joseph Patrick Shayo', 'FC-1983-049', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 114),
(294, 'FIRST_COMMUNION', '1985-09-15', 'Fr. Godefroy Masengo', 'FC-1985-050', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 115),
(295, 'FIRST_COMMUNION', '1987-12-25', 'Fr. Joseph Patrick Shayo', 'FC-1987-051', 'Received First Communion', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 116),
(296, 'CONFIRMATION', '1985-09-22', 'Bishop Telesphore Mkude', 'CONF-1985-001', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 35),
(297, 'CONFIRMATION', '1990-09-23', 'Bishop Telesphore Mkude', 'CONF-1990-002', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 36),
(298, 'CONFIRMATION', '1980-09-21', 'Bishop Telesphore Mkude', 'CONF-1980-003', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 40),
(299, 'CONFIRMATION', '1983-09-25', 'Bishop Telesphore Mkude', 'CONF-1983-004', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 41),
(300, 'CONFIRMATION', '2010-09-26', 'Bishop Telesphore Mkude', 'CONF-2010-005', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 42),
(301, 'CONFIRMATION', '2008-09-28', 'Bishop Telesphore Mkude', 'CONF-2008-006', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 44),
(302, 'CONFIRMATION', '2010-09-26', 'Bishop Telesphore Mkude', 'CONF-2010-007', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 45),
(303, 'CONFIRMATION', '1995-09-24', 'Bishop Telesphore Mkude', 'CONF-1995-008', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 48),
(304, 'CONFIRMATION', '1998-09-27', 'Bishop Telesphore Mkude', 'CONF-1998-009', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 49),
(305, 'CONFIRMATION', '1993-09-19', 'Bishop Telesphore Mkude', 'CONF-1993-010', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 51),
(306, 'CONFIRMATION', '1987-09-20', 'Bishop Telesphore Mkude', 'CONF-1987-011', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 56),
(307, 'CONFIRMATION', '1985-09-22', 'Bishop Telesphore Mkude', 'CONF-1985-012', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 57),
(308, 'CONFIRMATION', '1985-09-22', 'Bishop Telesphore Mkude', 'CONF-1985-013', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 61),
(309, 'CONFIRMATION', '1987-09-20', 'Bishop Telesphore Mkude', 'CONF-1987-014', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 62),
(310, 'CONFIRMATION', '1983-09-25', 'Bishop Telesphore Mkude', 'CONF-1983-015', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 65),
(311, 'CONFIRMATION', '1985-09-22', 'Bishop Telesphore Mkude', 'CONF-1985-016', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 66),
(312, 'CONFIRMATION', '2010-09-26', 'Bishop Telesphore Mkude', 'CONF-2010-017', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 67),
(313, 'CONFIRMATION', '1988-09-18', 'Bishop Telesphore Mkude', 'CONF-1988-018', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 69),
(314, 'CONFIRMATION', '1990-09-23', 'Bishop Telesphore Mkude', 'CONF-1990-019', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 71),
(315, 'CONFIRMATION', '1992-09-20', 'Bishop Telesphore Mkude', 'CONF-1992-020', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 72),
(316, 'CONFIRMATION', '1995-09-24', 'Bishop Telesphore Mkude', 'CONF-1995-021', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 74),
(317, 'CONFIRMATION', '1993-09-19', 'Bishop Telesphore Mkude', 'CONF-1993-022', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 75),
(318, 'CONFIRMATION', '1984-09-23', 'Bishop Telesphore Mkude', 'CONF-1984-023', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 77),
(319, 'CONFIRMATION', '1986-09-21', 'Bishop Telesphore Mkude', 'CONF-1986-024', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 78),
(320, 'CONFIRMATION', '2013-09-22', 'Bishop Telesphore Mkude', 'CONF-2013-025', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 79),
(321, 'CONFIRMATION', '1997-09-28', 'Bishop Telesphore Mkude', 'CONF-1997-026', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 82),
(322, 'CONFIRMATION', '1999-09-26', 'Bishop Telesphore Mkude', 'CONF-1999-027', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 83),
(323, 'CONFIRMATION', '1990-09-23', 'Bishop Telesphore Mkude', 'CONF-1990-028', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 86),
(324, 'CONFIRMATION', '1992-09-20', 'Bishop Telesphore Mkude', 'CONF-1992-029', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 87),
(325, 'CONFIRMATION', '1990-09-23', 'Bishop Telesphore Mkude', 'CONF-1990-030', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 91),
(326, 'CONFIRMATION', '1992-09-20', 'Bishop Telesphore Mkude', 'CONF-1992-031', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 92),
(327, 'CONFIRMATION', '1990-09-23', 'Bishop Telesphore Mkude', 'CONF-1990-032', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 97),
(328, 'CONFIRMATION', '1983-09-25', 'Bishop Telesphore Mkude', 'CONF-1983-033', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 98),
(329, 'CONFIRMATION', '1980-09-21', 'Bishop Telesphore Mkude', 'CONF-1980-034', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 99),
(330, 'CONFIRMATION', '1985-09-22', 'Bishop Telesphore Mkude', 'CONF-1985-035', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 100),
(331, 'CONFIRMATION', '1982-09-19', 'Bishop Telesphore Mkude', 'CONF-1982-036', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 101),
(332, 'CONFIRMATION', '1984-09-23', 'Bishop Telesphore Mkude', 'CONF-1984-037', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 102),
(333, 'CONFIRMATION', '1987-09-20', 'Bishop Telesphore Mkude', 'CONF-1987-038', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 103),
(334, 'CONFIRMATION', '1989-09-24', 'Bishop Telesphore Mkude', 'CONF-1989-039', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 104),
(335, 'CONFIRMATION', '1993-09-19', 'Bishop Telesphore Mkude', 'CONF-1993-040', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 105),
(336, 'CONFIRMATION', '1991-09-22', 'Bishop Telesphore Mkude', 'CONF-1991-041', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 106),
(337, 'CONFIRMATION', '1995-09-24', 'Bishop Telesphore Mkude', 'CONF-1995-042', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 107),
(338, 'CONFIRMATION', '1997-09-28', 'Bishop Telesphore Mkude', 'CONF-1997-043', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 108),
(339, 'CONFIRMATION', '2000-09-24', 'Bishop Telesphore Mkude', 'CONF-2000-044', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 109),
(340, 'CONFIRMATION', '2002-09-22', 'Bishop Telesphore Mkude', 'CONF-2002-045', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 110),
(341, 'CONFIRMATION', '1998-09-27', 'Bishop Telesphore Mkude', 'CONF-1998-046', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 111),
(342, 'CONFIRMATION', '1980-09-21', 'Bishop Telesphore Mkude', 'CONF-1980-047', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 112),
(343, 'CONFIRMATION', '1985-09-22', 'Bishop Telesphore Mkude', 'CONF-1985-048', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 113),
(344, 'CONFIRMATION', '1988-09-18', 'Bishop Telesphore Mkude', 'CONF-1988-049', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 114),
(345, 'CONFIRMATION', '1990-09-23', 'Bishop Telesphore Mkude', 'CONF-1990-050', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 115),
(346, 'CONFIRMATION', '1992-09-20', 'Bishop Telesphore Mkude', 'CONF-1992-051', 'Confirmed by Bishop Mkude', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 116),
(347, 'MARRIAGE', '2000-06-15', 'Fr. Joseph Patrick Shayo', 'MAR-2000-001', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 35),
(348, 'MARRIAGE', '2000-06-15', 'Fr. Joseph Patrick Shayo', 'MAR-2000-002', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 36),
(349, 'MARRIAGE', '1990-08-10', 'Fr. Godefroy Masengo', 'MAR-1990-003', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 40),
(350, 'MARRIAGE', '1990-08-10', 'Fr. Godefroy Masengo', 'MAR-1990-004', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 41),
(351, 'MARRIAGE', '2005-11-30', 'Fr. Joseph Patrick Shayo', 'MAR-2005-005', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 48),
(352, 'MARRIAGE', '2005-11-30', 'Fr. Joseph Patrick Shayo', 'MAR-2005-006', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 49),
(353, 'MARRIAGE', '2003-01-10', 'Fr. Godefroy Masengo', 'MAR-2003-007', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 51),
(354, 'MARRIAGE', '1995-01-10', 'Fr. Godefroy Masengo', 'MAR-1995-008', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 56),
(355, 'MARRIAGE', '1995-01-10', 'Fr. Godefroy Masengo', 'MAR-1995-009', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 57),
(356, 'MARRIAGE', '1998-08-14', 'Fr. Joseph Patrick Shayo', 'MAR-1998-010', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 61),
(357, 'MARRIAGE', '1998-08-14', 'Fr. Joseph Patrick Shayo', 'MAR-1998-011', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 62),
(358, 'MARRIAGE', '1996-07-25', 'Fr. Godefroy Masengo', 'MAR-1996-012', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 65),
(359, 'MARRIAGE', '1996-07-25', 'Fr. Godefroy Masengo', 'MAR-1996-013', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 66),
(360, 'MARRIAGE', '2008-05-18', 'Fr. Joseph Patrick Shayo', 'MAR-2008-014', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 71),
(361, 'MARRIAGE', '2008-05-18', 'Fr. Joseph Patrick Shayo', 'MAR-2008-015', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 72),
(362, 'MARRIAGE', '2006-08-22', 'Fr. Godefroy Masengo', 'MAR-2006-016', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 74),
(363, 'MARRIAGE', '2006-08-22', 'Fr. Godefroy Masengo', 'MAR-2006-017', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 75),
(364, 'MARRIAGE', '1997-10-05', 'Fr. Joseph Patrick Shayo', 'MAR-1997-018', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 77),
(365, 'MARRIAGE', '1997-10-05', 'Fr. Joseph Patrick Shayo', 'MAR-1997-019', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 78),
(366, 'MARRIAGE', '2010-07-15', 'Fr. Godefroy Masengo', 'MAR-2010-020', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 82),
(367, 'MARRIAGE', '2010-07-15', 'Fr. Godefroy Masengo', 'MAR-2010-021', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 83),
(368, 'MARRIAGE', '2004-03-10', 'Fr. Joseph Patrick Shayo', 'MAR-2004-022', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 86),
(369, 'MARRIAGE', '2004-03-10', 'Fr. Joseph Patrick Shayo', 'MAR-2004-023', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 87),
(370, 'MARRIAGE', '2002-09-28', 'Fr. Godefroy Masengo', 'MAR-2002-024', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 91),
(371, 'MARRIAGE', '2002-09-28', 'Fr. Godefroy Masengo', 'MAR-2002-025', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 92),
(372, 'MARRIAGE', '2000-01-15', 'Fr. Joseph Patrick Shayo', 'MAR-2000-026', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 97),
(373, 'MARRIAGE', '1990-07-20', 'Fr. Godefroy Masengo', 'MAR-1990-027', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 99),
(374, 'MARRIAGE', '1995-05-10', 'Fr. Joseph Patrick Shayo', 'MAR-1995-028', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 100),
(375, 'MARRIAGE', '1992-11-05', 'Fr. Godefroy Masengo', 'MAR-1992-029', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 101),
(376, 'MARRIAGE', '1994-07-25', 'Fr. Joseph Patrick Shayo', 'MAR-1994-030', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 102),
(377, 'MARRIAGE', '1997-09-10', 'Fr. Godefroy Masengo', 'MAR-1997-031', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 103),
(378, 'MARRIAGE', '1999-04-15', 'Fr. Joseph Patrick Shayo', 'MAR-1999-032', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 104),
(379, 'MARRIAGE', '2003-08-20', 'Fr. Godefroy Masengo', 'MAR-2003-033', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 105),
(380, 'MARRIAGE', '2001-12-10', 'Fr. Joseph Patrick Shayo', 'MAR-2001-034', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 106),
(381, 'MARRIAGE', '2005-10-05', 'Fr. Godefroy Masengo', 'MAR-2005-035', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 107),
(382, 'MARRIAGE', '2007-06-15', 'Fr. Joseph Patrick Shayo', 'MAR-2007-036', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 108),
(383, 'MARRIAGE', '2010-11-10', 'Fr. Godefroy Masengo', 'MAR-2010-037', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 109),
(384, 'MARRIAGE', '2012-07-20', 'Fr. Joseph Patrick Shayo', 'MAR-2012-038', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 110),
(385, 'MARRIAGE', '2008-04-10', 'Fr. Godefroy Masengo', 'MAR-2008-039', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 111),
(386, 'MARRIAGE', '1990-06-15', 'Fr. Joseph Patrick Shayo', 'MAR-1990-040', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 112),
(387, 'MARRIAGE', '1995-12-10', 'Fr. Godefroy Masengo', 'MAR-1995-041', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 113),
(388, 'MARRIAGE', '1998-03-15', 'Fr. Joseph Patrick Shayo', 'MAR-1998-042', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 114),
(389, 'MARRIAGE', '2000-09-10', 'Fr. Godefroy Masengo', 'MAR-2000-043', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 115),
(390, 'MARRIAGE', '2002-12-20', 'Fr. Joseph Patrick Shayo', 'MAR-2002-044', 'Married in Epifania Parish', '2026-07-03 14:43:19.000000', '2026-07-03 14:43:19.000000', 116);

-- --------------------------------------------------------

--
-- Table structure for table `mali_assetcategory`
--

CREATE TABLE `mali_assetcategory` (
  `id` bigint(20) NOT NULL,
  `name` varchar(100) NOT NULL,
  `description` longtext NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `mali_assetcategory`
--

INSERT INTO `mali_assetcategory` (`id`, `name`, `description`, `created_at`, `updated_at`) VALUES
(55, 'Kanisa', 'Vifaa vinavyopatikana katika jengo kuu la kanisa', '2026-07-03 14:58:30.000000', '2026-07-03 14:58:30.000000'),
(56, 'Sakrastia ya Mapadre', 'Vifaa katika sakrastia ya mapadre', '2026-07-03 14:58:30.000000', '2026-07-03 14:58:30.000000'),
(57, 'Sakrastia ya Watumishi na Walei', 'Vifaa katika sakrastia ya watumishi na walei', '2026-07-03 14:58:30.000000', '2026-07-03 14:58:30.000000'),
(58, 'Grotto', 'Vifaa katika eneo la grotto', '2026-07-03 14:58:30.000000', '2026-07-03 14:58:30.000000'),
(59, 'Ofisi ya Halmashauri ya Walei', 'Vifaa katika ofisi ya halmashauri ya walei', '2026-07-03 14:58:30.000000', '2026-07-03 14:58:30.000000'),
(60, 'Ofisi ya Viwawa', 'Vifaa katika ofisi ya vijana (Viwawa)', '2026-07-03 14:58:30.000000', '2026-07-03 14:58:30.000000'),
(61, 'Ofisi ya Kamati ya Ujenzi', 'Vifaa katika ofisi ya kamati ya ujenzi', '2026-07-03 14:58:30.000000', '2026-07-03 14:58:30.000000'),
(62, 'Ofisi ya Uwaka na Wawata', 'Vifaa katika ofisi ya Uwaka na Wawata', '2026-07-03 14:58:30.000000', '2026-07-03 14:58:30.000000'),
(63, 'Ofisi ya Katekista', 'Vifaa katika ofisi ya katekista', '2026-07-03 14:58:30.000000', '2026-07-03 14:58:30.000000'),
(64, 'Nyumba ya Mapadre', 'Vifaa katika nyumba ya mapadre', '2026-07-03 14:58:30.000000', '2026-07-03 14:58:30.000000'),
(65, 'Chumba cha Kulia', 'Vifaa katika chumba cha kulia (Dining Room)', '2026-07-03 14:58:30.000000', '2026-07-03 14:58:30.000000'),
(66, 'Chumba cha Kupumzika', 'Vifaa katika chumba cha kupumzika (Sitting Room)', '2026-07-03 14:58:30.000000', '2026-07-03 14:58:30.000000'),
(67, 'Chumba cha Wageni', 'Vifaa katika vyumba vya wageni', '2026-07-03 14:58:30.000000', '2026-07-03 14:58:30.000000'),
(68, 'Ofisi ya Paroko', 'Vifaa katika ofisi ya paroko', '2026-07-03 14:58:30.000000', '2026-07-03 14:58:30.000000'),
(69, 'Jikoni', 'Vifaa katika jikoni', '2026-07-03 14:58:30.000000', '2026-07-03 14:58:30.000000'),
(70, 'Zahanati', 'Vifaa katika zahanati', '2026-07-03 14:58:30.000000', '2026-07-03 14:58:30.000000'),
(71, 'Reception', 'Vifaa katika eneo la reception', '2026-07-03 14:58:30.000000', '2026-07-03 14:58:30.000000'),
(72, 'Maabara', 'Vifaa katika maabara ya zahanati', '2026-07-03 14:58:30.000000', '2026-07-03 14:58:30.000000'),
(73, 'Wodi za Wagonjwa', 'Vifaa katika wodi za wagonjwa', '2026-07-03 14:58:30.000000', '2026-07-03 14:58:30.000000'),
(74, 'Chumba cha Kufulia', 'Vifaa katika chumba cha kufulia', '2026-07-03 14:58:30.000000', '2026-07-03 14:58:30.000000'),
(75, 'Vyoo', 'Vifaa katika vyoo', '2026-07-03 14:58:30.000000', '2026-07-03 14:58:30.000000'),
(76, 'Ukumbi wa Kulia', 'Vifaa katika ukumbi wa kulia', '2026-07-03 14:58:30.000000', '2026-07-03 14:58:30.000000'),
(77, 'Shule ya Awali', 'Vifaa katika shule ya awali', '2026-07-03 14:58:30.000000', '2026-07-03 14:58:30.000000'),
(78, 'Stoo/Ghala', 'Vifaa katika stoo na ghala', '2026-07-03 14:58:30.000000', '2026-07-03 14:58:30.000000'),
(79, 'Ardhi na Mashamba', 'Mali ya ardhi na mashamba', '2026-07-03 14:58:30.000000', '2026-07-03 14:58:30.000000'),
(80, 'Mali Nyingine za Parokia', 'Mali nyingine mbalimbali za parokia', '2026-07-03 14:58:30.000000', '2026-07-03 14:58:30.000000');

-- --------------------------------------------------------

--
-- Table structure for table `mali_assetitem`
--

CREATE TABLE `mali_assetitem` (
  `id` bigint(20) NOT NULL,
  `name` varchar(200) NOT NULL,
  `quantity` int(11) NOT NULL,
  `condition` varchar(20) NOT NULL,
  `location` varchar(200) NOT NULL,
  `remarks` longtext NOT NULL,
  `entry_date` date NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `category_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `mali_assetitem`
--

INSERT INTO `mali_assetitem` (`id`, `name`, `quantity`, `condition`, `location`, `remarks`, `entry_date`, `created_at`, `updated_at`, `category_id`) VALUES
(258, 'Tabernakulo', 1, 'IN_USE', 'Madhabahu Kuu', 'Mahali pa kuweka Ekaristi Takatifu', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 55),
(259, 'Maji ya Baraka (100L)', 1, 'IN_USE', 'Mlango wa Kanisa', 'Ndoo kubwa ya maji ya baraka', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 55),
(260, 'Mabenchi', 79, 'IN_USE', 'Kanisani', 'Mabenchi ya mbao kwa ajili ya waumini', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 55),
(261, 'Viti vya Plastiki', 83, 'IN_USE', 'Kanisani', 'Viti vya plastiki kwa ajili ya waumini', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 55),
(262, 'Sanamu', 2, 'IN_USE', 'Kanisani', 'Sanamu za kidini', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 55),
(263, 'Msalaba', 1, 'IN_USE', 'Madhabahu Kuu', 'Msalaba mkuu wa madhabahu', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 55),
(264, 'Mimbari', 2, 'IN_USE', 'Sehemu ya Madhabahu', 'Mimbari za kusomea Neno la Mungu', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 55),
(265, 'Feni za Zamani', 10, 'IN_USE', 'Kanisani', 'Feni za zamani za dari', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 55),
(266, 'Feni Mpya', 10, 'IN_USE', 'Kanisani', 'Feni mpya za dari', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 55),
(267, 'Feni Ndogo', 3, 'IN_USE', 'Kanisani', 'Feni ndogo za kusimama', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 55),
(268, 'Feni ya Chini', 1, 'IN_USE', 'Kanisani', 'Feni ya sakafuni', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 55),
(269, 'Stabilizer Kubwa', 1, 'IN_USE', 'Kanisani', 'Kifaa cha kudhibiti umeme', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 55),
(270, 'Masanduku ya Sadaka', 9, 'IN_USE', 'Kanisani', 'Masanduku ya kukusanyia sadaka na zaka', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 55),
(271, 'Mabenchi ya Kupigia Magoti', 6, 'IN_USE', 'Kanisani', 'Mabenchi ya kupigia magoti wakati wa sala', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 55),
(272, 'Ubao wa Matangazo', 2, 'IN_USE', 'Kanisani', 'Vibao vya matangazo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 55),
(273, 'Picha za Njia ya Msalaba', 14, 'IN_USE', 'Kuta za Kanisa', 'Picha za Via Crucis', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 55),
(274, 'Vinara vya Mishumaa', 2, 'IN_USE', 'Kanisani', 'Vinara vya kuwekea mishumaa', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 55),
(275, 'Viti vya Altare', 7, 'IN_USE', 'Sehemu ya Madhabahu', 'Viti kwa ajili ya wahudumu wa madhabahu', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 55),
(276, 'Meza', 3, 'IN_USE', 'Kanisani', 'Meza mbalimbali', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 55),
(277, 'Panga Boi', 10, 'IN_USE', 'Stoo ya Kanisa', 'Vyombo vya bustani', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 55),
(278, 'Misalaba', 2, 'IN_USE', 'Sakrastia ya Mapadre', 'Misalaba ya maandamano', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(279, 'Kabati la Nguo', 2, 'IN_USE', 'Sakrastia ya Mapadre', 'Kabati la kuhifadhia mavazi ya Misa', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(280, 'Mashine ya Mikrofoni', 1, 'IN_USE', 'Sakrastia ya Mapadre', 'Mfumo wa sauti', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(281, 'Makalisi', 4, 'IN_USE', 'Sakrastia ya Mapadre', 'Makalisi ya Misa Takatifu', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(282, 'Siboria', 5, 'IN_USE', 'Sakrastia ya Mapadre', 'Siboria za kuwekea hostia', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(283, 'Kikombe Kidogo cha Divai', 1, 'IN_USE', 'Sakrastia ya Mapadre', 'Kikombe kidogo cha divai takatifu', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(284, 'Kikombe Kidogo cha Maji', 1, 'IN_USE', 'Sakrastia ya Mapadre', 'Kikombe kidogo cha maji', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(285, 'Sanamu', 1, 'IN_USE', 'Sakrastia ya Mapadre', 'Sanamu ya kidini', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(286, 'Meza', 1, 'IN_USE', 'Sakrastia ya Mapadre', 'Meza ndogo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(287, 'Mto wa Kupigia Magoti', 1, 'IN_USE', 'Sakrastia ya Mapadre', 'Mto wa kupigia magoti', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(288, 'Monstrance na Kitambaa Chake', 1, 'IN_USE', 'Sakrastia ya Mapadre', 'Monstrance ya kuabudia Ekaristi', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(289, 'Kitabu cha Masomo - Kiingereza', 1, 'IN_USE', 'Sakrastia ya Mapadre', 'Kitabu cha masomo kwa Kiingereza', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(290, 'Kitabu cha Masomo - Kiswahili', 1, 'IN_USE', 'Sakrastia ya Mapadre', 'Kitabu cha masomo kwa Kiswahili', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(291, 'Kitabu cha Altare - Kiingereza', 1, 'IN_USE', 'Sakrastia ya Mapadre', 'Kitabu cha altare kwa Kiingereza', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(292, 'Kitabu cha Altare - Kiswahili', 1, 'IN_USE', 'Sakrastia ya Mapadre', 'Kitabu cha altare kwa Kiswahili', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(293, 'Feni za Zamani', 7, 'NOT_IN_USE', 'Sakrastia ya Mapadre', 'Feni za zamani zisizofanya kazi', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(294, 'Kiti cha Kupigia Magoti cha Padre', 1, 'IN_USE', 'Sakrastia ya Mapadre', 'Kiti cha kupigia magoti wakati wa liturujia', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(295, 'Kiti cha Kukalia', 1, 'IN_USE', 'Sakrastia ya Mapadre', 'Kiti cha starehe', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(296, 'Tafakari Nasi', 2, 'IN_USE', 'Sakrastia ya Mapadre', 'Vitabu vya tafakari', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(297, 'Shajara', 1, 'IN_USE', 'Sakrastia ya Mapadre', 'Shajara ya parokia', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(298, 'Biblia', 4, 'IN_USE', 'Sakrastia ya Mapadre', 'Biblia Takatifu', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(299, 'Stola Nyekundu', 9, 'IN_USE', 'Sakrastia ya Mapadre', 'Stola nyekundu', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(300, 'Stola Zambarau', 3, 'IN_USE', 'Sakrastia ya Mapadre', 'Stola za rangi ya zambarau', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(301, 'Stola Nyeupe', 12, 'IN_USE', 'Sakrastia ya Mapadre', 'Stola nyeupe', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(302, 'Stola ya Kijani', 7, 'IN_USE', 'Sakrastia ya Mapadre', 'Stola za kijani', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(303, 'Kasula ya Kijani', 4, 'IN_USE', 'Sakrastia ya Mapadre', 'Kasula za kijani', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(304, 'Kasula Nyeupe', 6, 'IN_USE', 'Sakrastia ya Mapadre', 'Kasula nyeupe', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(305, 'Kasula Nyekundu', 4, 'IN_USE', 'Sakrastia ya Mapadre', 'Kasula nyekundu', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(306, 'Kasula ya Zambarau', 4, 'IN_USE', 'Sakrastia ya Mapadre', 'Kasula za rangi ya zambarau', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(307, 'Amisi', 2, 'IN_USE', 'Sakrastia ya Mapadre', 'Amisi kwa ajili ya liturujia', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(308, 'Sinkiti Nyekundu', 1, 'IN_USE', 'Sakrastia ya Mapadre', 'Sinkiti nyekundu', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(309, 'Koti la Maandamano (Humeral Veil)', 1, 'IN_USE', 'Sakrastia ya Mapadre', 'Koti la maandamano', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(310, 'Kitambaa Cheupe cha Askofu', 1, 'IN_USE', 'Sakrastia ya Mapadre', 'Kitambaa cheupe cha askofu', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(311, 'Alba ya Kijani', 4, 'IN_USE', 'Sakrastia ya Mapadre', 'Alba za kijani', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(312, 'Alba Nyeupe', 7, 'IN_USE', 'Sakrastia ya Mapadre', 'Alba nyeupe', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(313, 'Kanzu Nyeupe', 1, 'IN_USE', 'Sakrastia ya Mapadre', 'Kanzu nyeupe', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(314, 'Sinkiti Nyeupe', 1, 'IN_USE', 'Sakrastia ya Mapadre', 'Sinkiti nyeupe', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(315, 'Kitambaa cha Kufunika Msalaba - Zambarau', 5, 'IN_USE', 'Sakrastia ya Mapadre', 'Vitambaa vya zambarau vya kufunika msalaba', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(316, 'Kitambaa cha Kufunika Sibolium - Kijani', 2, 'IN_USE', 'Sakrastia ya Mapadre', 'Vitambaa vya kijani vya kufunika sibolium', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(317, 'Kitambaa cha Kufunika Sibolium - Nyeupe', 2, 'IN_USE', 'Sakrastia ya Mapadre', 'Vitambaa vyeupe vya kufunika sibolium', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(318, 'Kitambaa cha Kufunika Tabernakulo - Kijani', 2, 'IN_USE', 'Sakrastia ya Mapadre', 'Vitambaa vya kijani vya kufunika tabernakulo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(319, 'Kitambaa cha Kufunika Tabernakulo - Nyeupe', 4, 'IN_USE', 'Sakrastia ya Mapadre', 'Vitambaa vyeupe vya kufunika tabernakulo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(320, 'Kitambaa cha Kufunika Tabernakulo - Nyekundu', 2, 'IN_USE', 'Sakrastia ya Mapadre', 'Vitambaa vyekundu vya kufunika tabernakulo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(321, 'Kitambaa cha Altare - Nyeupe', 2, 'IN_USE', 'Sakrastia ya Mapadre', 'Vitambaa vyeupe vya altare', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(322, 'Kitambaa cha Altare - Nyekundu', 1, 'IN_USE', 'Sakrastia ya Mapadre', 'Kitambaa chekundu cha altare', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(323, 'Kitambaa cha Altare - Kijani', 2, 'IN_USE', 'Sakrastia ya Mapadre', 'Vitambaa vya kijani vya altare', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(324, 'Kitambaa cha Altare - Nyekundu (Kikubwa)', 3, 'IN_USE', 'Sakrastia ya Mapadre', 'Vitambaa vyekundu vikubwa vya altare', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(325, 'Kitambaa cha Altare - Zambarau', 1, 'IN_USE', 'Sakrastia ya Mapadre', 'Kitambaa cha zambarau cha altare', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(326, 'Kitambaa cha Kitabu cha Altare - Kijani', 2, 'IN_USE', 'Sakrastia ya Mapadre', 'Vitambaa vya kijani vya kitabu cha altare', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(327, 'Kitambaa cha Kitabu cha Altare - Zambarau', 1, 'IN_USE', 'Sakrastia ya Mapadre', 'Kitambaa cha zambarau cha kitabu cha altare', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(328, 'Kitambaa cha Kitabu cha Altare - Nyeupe', 15, 'IN_USE', 'Sakrastia ya Mapadre', 'Vitambaa vyeupe vya kitabu cha altare', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(329, 'Kitambaa cha Kitabu cha Altare - Nyekundu', 5, 'IN_USE', 'Sakrastia ya Mapadre', 'Vitambaa vyekundu vya kitabu cha altare', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(330, 'Vitambaa vya Mapambo - Kijani', 4, 'IN_USE', 'Sakrastia ya Mapadre', 'Vitambaa vya kijani vya mapambo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(331, 'Vitambaa vya Mapambo - Dhahabu', 2, 'IN_USE', 'Sakrastia ya Mapadre', 'Vitambaa vya dhahabu vya mapambo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(332, 'Vitambaa vya Mapambo - Nyeupe', 6, 'IN_USE', 'Sakrastia ya Mapadre', 'Vitambaa vyeupe vya mapambo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(333, 'Vitambaa vya Mapambo - Nyekundu', 8, 'IN_USE', 'Sakrastia ya Mapadre', 'Vitambaa vyekundu vya mapambo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(334, 'Kitambaa cha Mapambo - Zambarau', 1, 'IN_USE', 'Sakrastia ya Mapadre', 'Kitambaa cha zambarau cha mapambo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 56),
(335, 'Kabati la Nguo', 1, 'IN_USE', 'Sakrastia ya Watumishi', 'Kabati la kuhifadhia mavazi', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 57),
(336, 'Sanamu', 1, 'IN_USE', 'Sakrastia ya Watumishi', 'Sanamu ya kidini', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 57),
(337, 'Sanamu Mbovu', 1, 'BROKEN', 'Sakrastia ya Watumishi', 'Sanamu iliyoharibika', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 57),
(338, 'Meza', 1, 'IN_USE', 'Sakrastia ya Watumishi', 'Meza ndogo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 57),
(339, 'Pasi ya Mkaa', 1, 'IN_USE', 'Sakrastia ya Watumishi', 'Pasi ya mkaa', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 57),
(340, 'Pasi ya Umeme', 1, 'IN_USE', 'Sakrastia ya Watumishi', 'Pasi ya umeme', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 57),
(341, 'Stendi za Mishumaa', 2, 'IN_USE', 'Sakrastia ya Watumishi', 'Kwa ajili ya mishumaa ya Majilio, Kwaresma na Pasaka', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 57),
(342, 'Kinanda Kibovu', 1, 'BROKEN', 'Sakrastia ya Watumishi', 'Kinanda kilichoharibika', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 57),
(343, 'Vichetezo', 2, 'IN_USE', 'Sakrastia ya Watumishi', 'Vya kufukizia ubani', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 57),
(344, 'Vikapu vya Maua', 10, 'IN_USE', 'Sakrastia ya Watumishi', 'Vikapu vya kuwekea maua', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 57),
(345, 'Sanduku la Daftari za Kwaya', 1, 'IN_USE', 'Sakrastia ya Watumishi', 'Kuhifadhi daftari za kwaya', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 57),
(346, 'Kinu cha Kusaga Ubani', 1, 'IN_USE', 'Sakrastia ya Watumishi', 'Kwa ajili ya kusaga ubani', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 57),
(347, 'Kifaa cha Mkaa wa Ubani', 1, 'IN_USE', 'Sakrastia ya Watumishi', 'Chombo cha kuwekea mkaa wa ubani', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 57),
(348, 'Kanzu Nyeupe', 8, 'IN_USE', 'Sakrastia ya Watumishi', 'Kanzu nyeupe kwa ajili ya watumishi', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 57),
(349, 'Skafu Nyeupe', 9, 'IN_USE', 'Sakrastia ya Watumishi', 'Skafu nyeupe', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 57),
(350, 'Skafu za Kijani', 7, 'IN_USE', 'Sakrastia ya Watumishi', 'Skafu za kijani', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 57),
(351, 'Skafu za Zambarau', 7, 'IN_USE', 'Sakrastia ya Watumishi', 'Skafu za rangi ya zambarau', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 57),
(352, 'Skafu Nyekundu - Mistari ya Njano', 5, 'IN_USE', 'Sakrastia ya Watumishi', 'Skafu nyekundu zenye mistari ya njano', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 57),
(353, 'Skafu Nyekundu - Mistari Nyeupe', 5, 'IN_USE', 'Sakrastia ya Watumishi', 'Skafu nyekundu zenye mistari nyeupe', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 57),
(354, 'Skafu Nyekundu (Plain)', 7, 'IN_USE', 'Sakrastia ya Watumishi', 'Skafu nyekundu za kawaida', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 57),
(355, 'Sketi Nyekundu', 10, 'IN_USE', 'Sakrastia ya Watumishi', 'Sketi nyekundu kwa ajili ya watumishi', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 57),
(356, 'Koti Nyekundu', 17, 'IN_USE', 'Sakrastia ya Watumishi', 'Koti nyekundu kwa ajili ya watumishi', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 57),
(357, 'Majoho Meupe', 16, 'IN_USE', 'Sakrastia ya Watumishi', 'Majoho meupe kwa ajili ya watumishi', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 57),
(358, 'Skafu za Kijani (Nyongeza)', 7, 'IN_USE', 'Sakrastia ya Watumishi', 'Skafu za kijani za ziada', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 57),
(359, 'Skafu za Zambarau (Nyongeza)', 7, 'IN_USE', 'Sakrastia ya Watumishi', 'Skafu za zambarau za ziada', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 57),
(360, 'Skafu Nyekundu (Nyongeza)', 5, 'IN_USE', 'Sakrastia ya Watumishi', 'Skafu nyekundu za ziada', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 57),
(361, 'Sanamu', 1, 'IN_USE', 'Grotto', 'Sanamu kwenye grotto', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 58),
(362, 'Meza', 1, 'IN_USE', 'Grotto', 'Meza kwenye grotto', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 58),
(363, 'Sanduku la Sadaka', 1, 'IN_USE', 'Grotto', 'Sanduku la kukusanyia sadaka grottoni', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 58),
(364, 'Mabenchi', 10, 'IN_USE', 'Grotto', 'Mabenchi kwenye grotto', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 58),
(365, 'Mnara wa Kengele', 1, 'IN_USE', 'Eneo la Grotto', 'Mnara wa kengele', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 58),
(366, 'Stoo ya Vifaa vya Usafi', 1, 'IN_USE', 'Eneo la Grotto', 'Stoo ya kuhifadhia vifaa vya usafi', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 58),
(367, 'Kampyuta', 2, 'IN_USE', 'Ofisi ya H/Walei', 'Kampyuta za ofisi', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 59),
(368, 'Meza', 2, 'IN_USE', 'Ofisi ya H/Walei', 'Meza za ofisi', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 59),
(369, 'Viti', 5, 'IN_USE', 'Ofisi ya H/Walei', 'Viti vya ofisi', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 59),
(370, 'Kabati la Ofisi (Shelf)', 1, 'IN_USE', 'Ofisi ya H/Walei', 'Kabati la kuhifadhia faili', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 59),
(371, 'Mafaili', 47, 'IN_USE', 'Ofisi ya H/Walei', 'Mafaili ya ofisi', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 59),
(372, 'Printa', 1, 'IN_USE', 'Ofisi ya H/Walei', 'Printa inayofanya kazi', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 59),
(373, 'Printa (Haifanyi Kazi)', 1, 'BROKEN', 'Ofisi ya H/Walei', 'Printa iliyoharibika', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 59),
(374, 'Msalaba', 1, 'IN_USE', 'Ofisi ya H/Walei', 'Msalaba wa ukutani', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 59),
(375, 'Feni (Panga Boi)', 1, 'IN_USE', 'Ofisi ya H/Walei', 'Feni', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 59),
(376, 'Kalenda', 1, 'IN_USE', 'Ofisi ya H/Walei', 'Kalenda ya ukutani', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 59),
(377, 'Picha za Fremu', 2, 'IN_USE', 'Ofisi ya H/Walei', 'Picha za kidini zilizowekwa fremu', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 59),
(378, 'Vitambaa vya Mezani', 3, 'IN_USE', 'Ofisi ya H/Walei', 'Vitambaa vya kufunika meza', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 59),
(379, 'Mikseri (Haifanyi Kazi)', 1, 'NOT_IN_USE', 'Ofisi ya H/Walei', 'Mikseri iliyoharibika', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 59),
(380, 'Dust Bin', 1, 'IN_USE', 'Ofisi ya H/Walei', 'Takataka', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 59),
(381, 'Vifaa vya Usafi', 3, 'IN_USE', 'Ofisi ya H/Walei', 'Vyombo vya kusafisha', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 59),
(382, 'Mashine ya Kutoboa', 1, 'IN_USE', 'Ofisi ya H/Walei', 'Mashine ya kutoboa karatasi', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 59),
(383, 'Muhuri wa Ofisi', 1, 'IN_USE', 'Ofisi ya H/Walei', 'Muhuri wa ofisi', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 59),
(384, 'Kamba ya Umeme (Extension)', 1, 'IN_USE', 'Ofisi ya H/Walei', 'Kamba ya kuongeza umeme', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 59),
(385, 'Kikokotoo', 1, 'IN_USE', 'Ofisi ya H/Walei', 'Kikokotoo cha ofisi', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 59),
(386, 'TV', 2, 'IN_USE', 'Ofisi ya Viwawa', 'Televisheni', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 60),
(387, 'Kabati la Ukutani', 1, 'IN_USE', 'Ofisi ya Viwawa', 'Kabati la ukutani', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 60),
(388, 'Viti', 10, 'IN_USE', 'Ofisi ya Viwawa', 'Viti vya ofisi', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 60),
(389, 'Meza', 1, 'IN_USE', 'Ofisi ya Viwawa', 'Meza', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 60),
(390, 'Msalaba', 1, 'IN_USE', 'Ofisi ya Viwawa', 'Msalaba', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 60),
(391, 'Bango la Roho Mtakatifu', 1, 'IN_USE', 'Ofisi ya Viwawa', 'Bango la Roho Mtakatifu', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 60),
(392, 'Viti', 10, 'IN_USE', 'Ofisi ya Ujenzi', 'Viti vya ofisi', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 61),
(393, 'Meza', 1, 'IN_USE', 'Ofisi ya Ujenzi', 'Meza ya mikutano', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 61),
(394, 'Boksi za Vitambaa vya Mapambo', 2, 'IN_USE', 'Ofisi ya Uwaka', 'Boksi za kuhifadhia vitambaa vya mapambo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 62),
(395, 'Ofisi ya Mapadri - Grotto', 1, 'IN_USE', 'Eneo la Grotto', 'Ofisi ya katekista Grotto', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 62),
(396, 'Meza', 3, 'IN_USE', 'Ofisi ya Katekista', 'Meza za ofisi', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 63),
(397, 'Kampyuta', 1, 'IN_USE', 'Ofisi ya Katekista', 'Kampyuta ya ofisi', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 63),
(398, 'Sanamu', 1, 'IN_USE', 'Ofisi ya Katekista', 'Sanamu ya kidini', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 63),
(399, 'Viti', 4, 'IN_USE', 'Ofisi ya Katekista', 'Viti vya ofisi', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 63),
(400, 'Rozari Kubwa', 1, 'IN_USE', 'Ofisi ya Katekista', 'Rozari kubwa ya kufundishia', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 63),
(401, 'Kabati la Vyombo', 1, 'IN_USE', 'Chumba cha Kulia', 'Kabati la kuhifadhia vyombo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 64),
(402, 'Friji', 2, 'IN_USE', 'Chumba cha Kulia', 'Friji', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 64),
(403, 'Friza', 1, 'IN_USE', 'Chumba cha Kulia', 'Friza', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 64),
(404, 'Birika la Kuchemshia Maji', 1, 'IN_USE', 'Chumba cha Kulia', 'Birika la umeme la kuchemshia maji', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 64),
(405, 'Mashine ya Kuchuja Maji (Mbovu)', 1, 'BROKEN', 'Chumba cha Kulia', 'Mashine ya kuchuja maji iliyoharibika', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 64),
(406, 'Jiko la Gesi', 1, 'IN_USE', 'Chumba cha Kulia', 'Jiko la gesi', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 64),
(407, 'Chupa za Chai', 4, 'IN_USE', 'Chumba cha Kulia', 'Chupa za thermos', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 64),
(408, 'Vikombe', 38, 'IN_USE', 'Chumba cha Kulia', 'Vikombe vya kunywea', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 64),
(409, 'Bakuli Kubwa', 4, 'IN_USE', 'Chumba cha Kulia', 'Bakuli kubwa za kutumikia', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 64),
(410, 'Bakuli za Ukubwa wa Kati', 8, 'IN_USE', 'Chumba cha Kulia', 'Bakuli za ukubwa wa kati', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 64),
(411, 'Bakuli Ndogo', 5, 'IN_USE', 'Chumba cha Kulia', 'Bakuli ndogo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 64),
(412, 'Glasi', 41, 'IN_USE', 'Chumba cha Kulia', 'Glasi za kunywea', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 64),
(413, 'Vijiko', 21, 'IN_USE', 'Chumba cha Kulia', 'Vijiko vya kutumikia', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 64),
(414, 'Sanamu', 2, 'IN_USE', 'Chumba cha Kulia', 'Sanamu ndogo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 64),
(415, 'Feni', 1, 'IN_USE', 'Chumba cha Kulia', 'Feni ya dari', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 64),
(416, 'Taa za Urembo', 2, 'IN_USE', 'Chumba cha Kulia', 'Taa za mapambo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 64),
(417, 'Swichi za Taa', 2, 'IN_USE', 'Chumba cha Kulia', 'Swichi za taa', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 64),
(418, 'Swichi ya Feni', 1, 'IN_USE', 'Chumba cha Kulia', 'Swichi ya feni', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 64),
(419, 'Meza ya Chakula', 1, 'IN_USE', 'Chumba cha Kulia', 'Meza kubwa ya kulia', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 64),
(420, 'Viti vya Kulia', 5, 'IN_USE', 'Chumba cha Kulia', 'Viti vya kulia', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 64),
(421, 'Meza Ndogo', 1, 'IN_USE', 'Chumba cha Kulia', 'Meza ndogo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 64),
(422, 'Tenga la Matunda', 1, 'IN_USE', 'Chumba cha Kulia', 'Tenga la kuwekea matunda', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 64),
(423, 'Hand Soap', 1, 'IN_USE', 'Chumba cha Kulia', 'Sabuni ya kioevu', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 64),
(424, 'Kikapu cha Matunda (Plastiki)', 1, 'IN_USE', 'Chumba cha Kulia', 'Kikapu cha plastiki cha matunda', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 64),
(425, 'Sahani za Kutumikia', 4, 'IN_USE', 'Chumba cha Kulia', 'Sahani za kutumikia', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 64),
(426, 'Sahani Kubwa', 25, 'IN_USE', 'Chumba cha Kulia', 'Sahani kubwa za chakula', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 64),
(427, 'Sahani Ndogo', 10, 'IN_USE', 'Chumba cha Kulia', 'Sahani ndogo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 64),
(428, 'Pazia', 9, 'IN_USE', 'Chumba cha Kulia', 'Mapazia ya dirisha', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 64),
(429, 'Fimbo za Pazia', 6, 'IN_USE', 'Chumba cha Kulia', 'Fimbo za kuwekea mapazia', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 64),
(430, 'Jagi la Plastiki', 1, 'IN_USE', 'Chumba cha Kulia', 'Jagi la plastiki la maji', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 64),
(431, 'Uma', 57, 'IN_USE', 'Chumba cha Kulia', 'Uma za chakula', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 64),
(432, 'Visu', 4, 'IN_USE', 'Chumba cha Kulia', 'Visu vya jikoni', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 64),
(433, 'Kepeti za Chakula', 6, 'IN_USE', 'Chumba cha Kulia', 'Kepeti za kuwekea chakula', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 64),
(434, 'Vijiko vya Chai', 23, 'IN_USE', 'Chumba cha Kulia', 'Vijiko vya chai', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 64),
(435, 'Vyombo vya Kinanda', 5, 'IN_USE', 'Chumba cha Kulia', 'Vyombo vya muziki', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 64),
(436, 'Vinanda Vilibovu', 3, 'BROKEN', 'Chumba cha Kulia', 'Vyombo vya muziki vilivyoharibika', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 64),
(437, 'Swichi ya Taa', 1, 'IN_USE', 'Chumba cha Kupumzika', 'Swichi ya taa', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 66),
(438, 'Swichi ya Feni', 1, 'IN_USE', 'Chumba cha Kupumzika', 'Swichi ya feni', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 66),
(439, 'Sofa', 3, 'IN_USE', 'Chumba cha Kupumzika', 'Sofa za chumba cha kupumzika', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 66),
(440, 'Mito ya Sofa', 2, 'IN_USE', 'Chumba cha Kupumzika', 'Mito ya sofa', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 66),
(441, 'Foronya', 2, 'IN_USE', 'Chumba cha Kupumzika', 'Foronya za sofa', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 66),
(442, 'Vitambaa', 7, 'IN_USE', 'Chumba cha Kupumzika', 'Vitambaa vya kujifunika', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 66),
(443, 'Meza', 2, 'IN_USE', 'Chumba cha Kupumzika', 'Meza za kahawa', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 66),
(444, 'Dust Bin', 1, 'IN_USE', 'Chumba cha Kupumzika', 'Takataka', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 66),
(445, 'Mti wa Krismasi', 1, 'IN_USE', 'Chumba cha Kupumzika', 'Mti wa mapambo wa Krismasi', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 66),
(446, 'Sanamu', 1, 'IN_USE', 'Chumba cha Kupumzika', 'Sanamu ya kidini', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 66),
(447, 'Picha', 8, 'IN_USE', 'Chumba cha Kupumzika', 'Picha zilizowekwa fremu', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 66),
(448, 'Kitabu cha Wageni', 1, 'IN_USE', 'Chumba cha Kupumzika', 'Kitabu cha wageni', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 66),
(449, 'Albamu', 3, 'IN_USE', 'Chumba cha Kupumzika', 'Albamu za picha', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 66),
(450, 'Mapazia', 8, 'IN_USE', 'Chumba cha Kupumzika', 'Mapazia ya madirisha', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 66),
(451, 'Fimbo za Mapazia', 5, 'IN_USE', 'Chumba cha Kupumzika', 'Fimbo za mapazia', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 66),
(452, 'Dekoda', 2, 'IN_USE', 'Chumba cha Kupumzika', 'Dekoda za TV', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 66),
(453, 'TV', 1, 'IN_USE', 'Chumba cha Kupumzika', 'Televisheni ya chumba cha kupumzika', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 66),
(454, 'Feni', 1, 'IN_USE', 'Chumba cha Kupumzika', 'Feni ya dari', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 66),
(455, 'Rimoti', 2, 'IN_USE', 'Chumba cha Kupumzika', 'Rimoti za TV', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 66),
(456, 'Stuli Ndogo', 3, 'IN_USE', 'Chumba cha Kupumzika', 'Stuli ndogo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 66),
(457, 'Meza Ndogo', 2, 'IN_USE', 'Chumba cha Kupumzika', 'Meza ndogo za pembeni', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 66),
(458, 'Taa za Urembo', 2, 'IN_USE', 'Chumba cha Kupumzika', 'Taa za mapambo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 66),
(459, 'Kitanda - Chumba 01 Ghorofa ya Chini', 1, 'IN_USE', 'Chumba cha Wageni 01', 'Kitanda kimoja', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(460, 'Godoro - Chumba 01', 1, 'IN_USE', 'Chumba cha Wageni 01', 'Godoro la kitanda', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(461, 'Neti - Chumba 01', 1, 'IN_USE', 'Chumba cha Wageni 01', 'Neti ya kuzuia mbu', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(462, 'Mapazia - Chumba 01', 6, 'IN_USE', 'Chumba cha Wageni 01', 'Mapazia ya chumbani', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(463, 'Fimbo za Mapazia - Chumba 01', 4, 'IN_USE', 'Chumba cha Wageni 01', 'Fimbo za mapazia', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(464, 'Kiti - Chumba 01', 1, 'IN_USE', 'Chumba cha Wageni 01', 'Kiti', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(465, 'Sofa - Chumba 01', 1, 'IN_USE', 'Chumba cha Wageni 01', 'Sofa ndogo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(466, 'Ndoo - Chumba 01', 1, 'IN_USE', 'Chumba cha Wageni 01', 'Ndoo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(467, 'Shawa - Chumba 01', 1, 'IN_USE', 'Chumba cha Wageni 01', 'Mfumo wa shawa', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(468, 'Kabati - Chumba 01', 1, 'IN_USE', 'Chumba cha Wageni 01', 'Kabati la nguo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(469, 'Vitambaa - Chumba 01', 66, 'IN_USE', 'Chumba cha Wageni 01', 'Vitambaa vya kitanda', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(470, 'Mashuka - Chumba 01', 3, 'IN_USE', 'Chumba cha Wageni 01', 'Mashuka ya kitanda', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(471, 'Mto - Chumba 01', 1, 'IN_USE', 'Chumba cha Wageni 01', 'Mto', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(472, 'Foronya - Chumba 01', 1, 'IN_USE', 'Chumba cha Wageni 01', 'Foronya', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(473, 'Taulo - Chumba 01', 1, 'IN_USE', 'Chumba cha Wageni 01', 'Taulo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(474, 'Foronya Ndogo - Chumba 01', 7, 'IN_USE', 'Chumba cha Wageni 01', 'Foronya ndogo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(475, 'Msalaba - Chumba 01', 1, 'IN_USE', 'Chumba cha Wageni 01', 'Msalaba wa ukutani', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(476, 'Swichi - Chumba 01', 1, 'IN_USE', 'Chumba cha Wageni 01', 'Swichi ya taa', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(477, 'Godoro - Chumba 02 Ghorofa ya Kwanza', 1, 'IN_USE', 'Chumba cha Wageni 02', 'Godoro', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(478, 'Kitanda - Chumba 02', 1, 'IN_USE', 'Chumba cha Wageni 02', 'Kitanda', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(479, 'Kabati - Chumba 02', 1, 'IN_USE', 'Chumba cha Wageni 02', 'Kabati', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(480, 'Mashuka - Chumba 02', 10, 'IN_USE', 'Chumba cha Wageni 02', 'Mashuka', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(481, 'Foronya - Chumba 02', 10, 'IN_USE', 'Chumba cha Wageni 02', 'Foronya', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(482, 'Taulo - Chumba 02', 3, 'IN_USE', 'Chumba cha Wageni 02', 'Taulo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(483, 'Vitambaa - Chumba 02', 4, 'IN_USE', 'Chumba cha Wageni 02', 'Vitambaa', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(484, 'Kiti - Chumba 02', 1, 'IN_USE', 'Chumba cha Wageni 02', 'Kiti', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(485, 'Feni - Chumba 02', 1, 'IN_USE', 'Chumba cha Wageni 02', 'Feni', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(486, 'Pazia - Chumba 02', 1, 'IN_USE', 'Chumba cha Wageni 02', 'Pazia', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(487, 'Fimbo - Chumba 02', 1, 'IN_USE', 'Chumba cha Wageni 02', 'Fimbo ya pazia', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(488, 'Chandarua - Chumba 02', 1, 'IN_USE', 'Chumba cha Wageni 02', 'Chandarua', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(489, 'Mito - Chumba 02', 3, 'IN_USE', 'Chumba cha Wageni 02', 'Mito', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(490, 'Godoro - Chumba 03', 1, 'IN_USE', 'Chumba cha Wageni 03', 'Godoro', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(491, 'Kitanda - Chumba 03', 1, 'IN_USE', 'Chumba cha Wageni 03', 'Kitanda', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(492, 'Vyandarua - Chumba 03', 2, 'IN_USE', 'Chumba cha Wageni 03', 'Vyandarua', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(493, 'Meza - Chumba 03', 1, 'IN_USE', 'Chumba cha Wageni 03', 'Meza', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(494, 'Kiti - Chumba 03', 1, 'IN_USE', 'Chumba cha Wageni 03', 'Kiti', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(495, 'Mapazia - Chumba 03', 2, 'IN_USE', 'Chumba cha Wageni 03', 'Mapazia', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(496, 'Fimbo za Mapazia - Chumba 03', 1, 'IN_USE', 'Chumba cha Wageni 03', 'Fimbo za mapazia', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(497, 'Mto - Chumba 03', 1, 'IN_USE', 'Chumba cha Wageni 03', 'Mto', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(498, 'Kabati - Chumba 03', 1, 'IN_USE', 'Chumba cha Wageni 03', 'Kabati', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(499, 'Ndoo na Kopo - Chumba 03', 1, 'IN_USE', 'Chumba cha Wageni 03', 'Ndoo na kopo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(500, 'Godoro - Chumba 04', 1, 'IN_USE', 'Chumba cha Wageni 04', 'Godoro', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(501, 'Kitanda - Chumba 04', 1, 'IN_USE', 'Chumba cha Wageni 04', 'Kitanda', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(502, 'Kabati - Chumba 04', 3, 'IN_USE', 'Chumba cha Wageni 04', 'Kabati', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(503, 'Feni - Chumba 04', 1, 'IN_USE', 'Chumba cha Wageni 04', 'Feni', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(504, 'Mapazia - Chumba 04', 6, 'IN_USE', 'Chumba cha Wageni 04', 'Mapazia', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(505, 'Fimbo za Mapazia - Chumba 04', 3, 'IN_USE', 'Chumba cha Wageni 04', 'Fimbo za mapazia', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(506, 'Mto - Chumba 04', 1, 'IN_USE', 'Chumba cha Wageni 04', 'Mto', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(507, 'Meza - Chumba 04', 1, 'IN_USE', 'Chumba cha Wageni 04', 'Meza', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(508, 'Foronya - Chumba 04', 10, 'IN_USE', 'Chumba cha Wageni 04', 'Foronya', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(509, 'Mashuka - Chumba 04', 7, 'IN_USE', 'Chumba cha Wageni 04', 'Mashuka', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(510, 'Vitambaa - Chumba 04', 10, 'IN_USE', 'Chumba cha Wageni 04', 'Vitambaa', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(511, 'Taulo - Chumba 04', 1, 'IN_USE', 'Chumba cha Wageni 04', 'Taulo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(512, 'Godoro - Paroko Mwenza', 1, 'IN_USE', 'Chumba cha Paroko Mwenza', 'Godoro', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(513, 'Kitambaa - Paroko Mwenza', 1, 'IN_USE', 'Chumba cha Paroko Mwenza', 'Kitambaa cha kitanda', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(514, 'Kiti - Paroko Mwenza', 1, 'IN_USE', 'Chumba cha Paroko Mwenza', 'Kiti', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(515, 'Meza - Paroko Mwenza', 1, 'IN_USE', 'Chumba cha Paroko Mwenza', 'Meza', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(516, 'Kabati - Paroko Mwenza', 1, 'IN_USE', 'Chumba cha Paroko Mwenza', 'Kabati', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(517, 'Feni - Paroko Mwenza', 2, 'IN_USE', 'Chumba cha Paroko Mwenza', 'Feni', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(518, 'Mto - Paroko Mwenza', 1, 'IN_USE', 'Chumba cha Paroko Mwenza', 'Mto', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(519, 'Dust Bin - Paroko Mwenza', 1, 'IN_USE', 'Chumba cha Paroko Mwenza', 'Takataka', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(520, 'Mapazia - Paroko Mwenza', 5, 'IN_USE', 'Chumba cha Paroko Mwenza', 'Mapazia', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(521, 'Ndoo Ndogo - Paroko Mwenza', 1, 'IN_USE', 'Chumba cha Paroko Mwenza', 'Ndoo ndogo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(522, 'Mashuka - Paroko Mwenza', 7, 'IN_USE', 'Chumba cha Paroko Mwenza', 'Mashuka', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(523, 'Foronya - Paroko Mwenza', 10, 'IN_USE', 'Chumba cha Paroko Mwenza', 'Foronya', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(524, 'Stuli - Paroko Mwenza', 1, 'IN_USE', 'Chumba cha Paroko Mwenza', 'Stuli', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(525, 'Stabilizer - Paroko Mwenza', 1, 'IN_USE', 'Chumba cha Paroko Mwenza', 'Stabilizer', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(526, 'Meza - Chumba 05', 2, 'IN_USE', 'Chumba cha Wageni 05', 'Meza', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(527, 'Karabai - Chumba 05', 3, 'NOT_IN_USE', 'Chumba cha Wageni 05', 'Karabai zisizotumika', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(528, 'Kitanda - Chumba 05', 1, 'IN_USE', 'Chumba cha Wageni 05', 'Kitanda', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(529, 'Mzani - Chumba 05', 1, 'NOT_IN_USE', 'Chumba cha Wageni 05', 'Mzani usiotumika', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(530, 'Kiti - Chumba 05', 1, 'IN_USE', 'Chumba cha Wageni 05', 'Kiti', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(531, 'Kabati - Chumba 05', 1, 'IN_USE', 'Chumba cha Wageni 05', 'Kabati', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(532, 'Feni - Chumba 05', 2, 'NOT_IN_USE', 'Chumba cha Wageni 05', 'Feni zisizotumika', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(533, 'Pasi - Chumba 05', 2, 'IN_USE', 'Chumba cha Wageni 05', 'Pasi', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(534, 'Godoro - Paroko', 1, 'IN_USE', 'Chumba cha Paroko', 'Godoro', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(535, 'Kitanda - Paroko', 1, 'IN_USE', 'Chumba cha Paroko', 'Kitanda', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(536, 'Neti - Paroko', 1, 'IN_USE', 'Chumba cha Paroko', 'Neti ya mbu', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(537, 'Meza Kubwa - Paroko', 1, 'IN_USE', 'Chumba cha Paroko', 'Meza kubwa', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(538, 'Meza Ndogo - Paroko', 1, 'IN_USE', 'Chumba cha Paroko', 'Meza ndogo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(539, 'Kiti - Paroko', 1, 'IN_USE', 'Chumba cha Paroko', 'Kiti', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(540, 'Chandarua - Paroko', 1, 'IN_USE', 'Chumba cha Paroko', 'Chandarua', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(541, 'Kabati - Paroko', 1, 'IN_USE', 'Chumba cha Paroko', 'Kabati', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(542, 'Ndoo - Paroko', 3, 'IN_USE', 'Chumba cha Paroko', 'Ndoo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(543, 'Feni - Paroko', 1, 'IN_USE', 'Chumba cha Paroko', 'Feni', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(544, 'Mapazia - Paroko', 6, 'IN_USE', 'Chumba cha Paroko', 'Mapazia', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(545, 'Shuka - Paroko', 7, 'IN_USE', 'Chumba cha Paroko', 'Shuka', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(546, 'Hita - Paroko', 1, 'IN_USE', 'Chumba cha Paroko', 'Hita ya umeme', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(547, 'AC - Paroko', 1, 'IN_USE', 'Chumba cha Paroko', 'Air conditioner', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(548, 'Fimbo za Mapazia - Paroko', 4, 'IN_USE', 'Chumba cha Paroko', 'Fimbo za mapazia', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(549, 'Foronya za Shuka - Paroko', 8, 'IN_USE', 'Chumba cha Paroko', 'Foronya za shuka', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(550, 'Mito - Paroko', 2, 'IN_USE', 'Chumba cha Paroko', 'Mito', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 67),
(551, 'Meza - Ofisi ya Ziada', 1, 'IN_USE', 'Ofisi ya Ziada', 'Meza', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 68),
(552, 'Viti - Ofisi ya Ziada', 3, 'IN_USE', 'Ofisi ya Ziada', 'Viti', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 68),
(553, 'Mapazia - Ofisi ya Ziada', 10, 'IN_USE', 'Ofisi ya Ziada', 'Mapazia', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 68),
(554, 'Dust Bin - Ofisi ya Ziada', 1, 'IN_USE', 'Ofisi ya Ziada', 'Takataka', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 68),
(555, 'Stuli - Ofisi ya Ziada', 1, 'IN_USE', 'Ofisi ya Ziada', 'Stuli', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 68),
(556, 'Meza - Ofisi ya Paroko Mwenza', 2, 'IN_USE', 'Ofisi ya Paroko Mwenza', 'Meza', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 68),
(557, 'Viti - Ofisi ya Paroko Mwenza', 3, 'IN_USE', 'Ofisi ya Paroko Mwenza', 'Viti', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 68),
(558, 'Msalaba - Ofisi ya Paroko Mwenza', 1, 'IN_USE', 'Ofisi ya Paroko Mwenza', 'Msalaba', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 68),
(559, 'Dust Bin - Ofisi ya Paroko Mwenza', 1, 'IN_USE', 'Ofisi ya Paroko Mwenza', 'Takataka', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 68),
(560, 'Kabati - Ofisi ya Paroko Mwenza', 1, 'IN_USE', 'Ofisi ya Paroko Mwenza', 'Kabati', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 68),
(561, 'Feni - Ofisi ya Paroko Mwenza', 1, 'IN_USE', 'Ofisi ya Paroko Mwenza', 'Feni', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 68),
(562, 'Vitambaa - Ofisi ya Paroko Mwenza', 3, 'IN_USE', 'Ofisi ya Paroko Mwenza', 'Vitambaa', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 68),
(563, 'Key Board - Ofisi ya Paroko Mwenza', 1, 'IN_USE', 'Ofisi ya Paroko Mwenza', 'Kibodi', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 68),
(564, 'Mota - Ofisi ya Paroko Mwenza', 1, 'IN_USE', 'Ofisi ya Paroko Mwenza', 'Mota ya kompyuta', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 68),
(565, 'Screen - Ofisi ya Paroko Mwenza', 1, 'IN_USE', 'Ofisi ya Paroko Mwenza', 'Screen ya kompyuta', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 68);
INSERT INTO `mali_assetitem` (`id`, `name`, `quantity`, `condition`, `location`, `remarks`, `entry_date`, `created_at`, `updated_at`, `category_id`) VALUES
(566, 'Mouse - Ofisi ya Paroko Mwenza', 1, 'IN_USE', 'Ofisi ya Paroko Mwenza', 'Mouse', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 68),
(567, 'Picha - Ofisi ya Paroko Mwenza', 2, 'IN_USE', 'Ofisi ya Paroko Mwenza', 'Picha', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 68),
(568, 'Kalenda - Ofisi ya Paroko Mwenza', 1, 'IN_USE', 'Ofisi ya Paroko Mwenza', 'Kalenda', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 68),
(569, 'Meza - Ofisi ya Paroko', 2, 'IN_USE', 'Ofisi ya Paroko', 'Meza', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 68),
(570, 'Kabati - Ofisi ya Paroko', 2, 'IN_USE', 'Ofisi ya Paroko', 'Kabati', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 68),
(571, 'Kochi - Ofisi ya Paroko', 1, 'IN_USE', 'Ofisi ya Paroko', 'Seti ya kochi', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 68),
(572, 'Kiti - Ofisi ya Paroko', 1, 'IN_USE', 'Ofisi ya Paroko', 'Kiti', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 68),
(573, 'Mapazia - Ofisi ya Paroko', 6, 'IN_USE', 'Ofisi ya Paroko', 'Mapazia', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 68),
(574, 'Vinanda - Ofisi ya Paroko', 2, 'IN_USE', 'Ofisi ya Paroko', 'Vinanda', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 68),
(575, 'Screen - Ofisi ya Paroko', 1, 'IN_USE', 'Ofisi ya Paroko', 'Screen', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 68),
(576, 'Msalaba - Ofisi ya Paroko', 1, 'IN_USE', 'Ofisi ya Paroko', 'Msalaba', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 68),
(577, 'Picha - Ofisi ya Paroko', 4, 'IN_USE', 'Ofisi ya Paroko', 'Picha', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 68),
(578, 'Feni - Ofisi ya Paroko', 1, 'IN_USE', 'Ofisi ya Paroko', 'Feni', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 68),
(579, 'Ndoo za Rangi - Ofisi ya Paroko', 4, 'IN_USE', 'Ofisi ya Paroko', 'Ndoo za rangi', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 68),
(580, 'White Skim - Ofisi ya Paroko', 1, 'IN_USE', 'Ofisi ya Paroko', 'White skim', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 68),
(581, 'Printa - Ofisi ya Paroko', 1, 'IN_USE', 'Ofisi ya Paroko', 'Printa', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 68),
(582, 'Sufuria', 16, 'IN_USE', 'Jikoni', 'Sufuria', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(583, 'Dish', 2, 'IN_USE', 'Jikoni', 'Dish', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(584, 'Mifuniko', 11, 'IN_USE', 'Jikoni', 'Mifuniko ya vyungu', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(585, 'Chupa za Chai', 5, 'IN_USE', 'Jikoni', 'Chupa za chai', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(586, 'Jagi za Plastiki', 3, 'IN_USE', 'Jikoni', 'Jagi za plastiki', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(587, 'Chips Cooker', 1, 'IN_USE', 'Jikoni', 'Kifaa cha kupikia chips', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(588, 'Rice Cooker', 1, 'IN_USE', 'Jikoni', 'Kifaa cha kupikia wali', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(589, 'Kipashio Mkate', 1, 'IN_USE', 'Jikoni', 'Kipashio cha mkate', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(590, 'Kihifadhi cha Mkate', 1, 'IN_USE', 'Jikoni', 'Kihifadhi mkate', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(591, 'Mtungi wa Gesi', 1, 'IN_USE', 'Jikoni', 'Mtungi wa gesi', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(592, 'Jiko la Gesi', 1, 'IN_USE', 'Jikoni', 'Jiko la gesi', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(593, 'Flampeni', 3, 'IN_USE', 'Jikoni', 'Flampeni', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(594, 'Machujio', 8, 'IN_USE', 'Jikoni', 'Machujio', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(595, 'Hot Pot', 5, 'IN_USE', 'Jikoni', 'Hot pot', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(596, 'Dust Bin', 7, 'IN_USE', 'Jikoni', 'Takataka', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(597, 'Microwave', 1, 'IN_USE', 'Jikoni', 'Microwave', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(598, 'Brenda', 1, 'IN_USE', 'Jikoni', 'Brenda', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(599, 'Tenga la Vitunguu', 1, 'IN_USE', 'Jikoni', 'Tenga la vitunguu', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(600, 'Birika la Kuchemshia Maji', 1, 'IN_USE', 'Jikoni', 'Birika la kuchemshia maji', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(601, 'Mashine ya Kuchuja Maji (Mbovu)', 1, 'BROKEN', 'Jikoni', 'Mashine ya kuchuja maji iliyoharibika', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(602, 'Friji', 1, 'IN_USE', 'Jikoni', 'Friji', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(603, 'Friza', 1, 'IN_USE', 'Jikoni', 'Friza', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(604, 'Visosi', 2, 'IN_USE', 'Jikoni', 'Visosi', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(605, 'Vikombe', 39, 'IN_USE', 'Jikoni', 'Vikombe', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(606, 'Majagi ya Glass', 2, 'IN_USE', 'Jikoni', 'Majagi ya glass', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(607, 'Majagi ya Plastiki', 4, 'IN_USE', 'Jikoni', 'Majagi ya plastiki', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(608, 'Matenga ya Nguo', 2, 'IN_USE', 'Jikoni', 'Matenga ya nguo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(609, 'Stuli', 4, 'IN_USE', 'Jikoni', 'Stuli', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(610, 'Kitunzio cha Sukari', 1, 'IN_USE', 'Jikoni', 'Kitunzio cha sukari', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(611, 'Trei za Chakula', 6, 'IN_USE', 'Jikoni', 'Trei za chakula', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(612, 'Trei za Matunda', 2, 'IN_USE', 'Jikoni', 'Trei za matunda', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(613, 'Mashine ya Kufulia', 1, 'IN_USE', 'Jikoni', 'Mashine ya kufulia nguo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(614, 'Meza za Kunyoshea Nguo', 2, 'IN_USE', 'Jikoni', 'Meza za kunyoshea nguo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(615, 'Pasi', 2, 'IN_USE', 'Jikoni', 'Pasi', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(616, 'Feni', 3, 'IN_USE', 'Jikoni', 'Feni', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(617, 'Miko', 4, 'IN_USE', 'Jikoni', 'Miko', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(618, 'Kifaa cha Kuchujia Maji Machafu', 1, 'IN_USE', 'Jikoni', 'Kifaa cha kuchujia maji machafu', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(619, 'Garoni', 10, 'IN_USE', 'Jikoni', 'Garoni', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(620, 'Sahani Kubwa', 25, 'IN_USE', 'Jikoni', 'Sahani kubwa', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(621, 'Sahani Ndogo', 11, 'IN_USE', 'Jikoni', 'Sahani ndogo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(622, 'Bakuli Kubwa', 6, 'IN_USE', 'Jikoni', 'Bakuli kubwa', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(623, 'Bakuli za Ukubwa wa Kati', 9, 'IN_USE', 'Jikoni', 'Bakuli za ukubwa wa kati', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(624, 'Bakuli Ndogo', 5, 'IN_USE', 'Jikoni', 'Bakuli ndogo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(625, 'Hand Soap', 2, 'IN_USE', 'Jikoni', 'Hand soap', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(626, 'Meza', 13, 'IN_USE', 'Jikoni', 'Meza', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(627, 'Kabati la Vyombo', 4, 'IN_USE', 'Jikoni', 'Kabati la vyombo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(628, 'Meza ya Chakula', 1, 'IN_USE', 'Jikoni', 'Meza ya chakula', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(629, 'Viti vya Chakula', 6, 'IN_USE', 'Jikoni', 'Viti vya chakula', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 69),
(630, 'Mapazia', 4, 'IN_USE', 'Ukumbini', 'Mapazia', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 76),
(631, 'Fimbo', 3, 'IN_USE', 'Ukumbini', 'Fimbo za mapazia', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 76),
(632, 'Picha', 1, 'IN_USE', 'Ukumbini', 'Picha', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 76),
(633, 'Fire', 2, 'IN_USE', 'Ukumbini', 'Fire extinguisher', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 76),
(634, 'Table', 2, 'IN_USE', 'Reception', 'Meza', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 71),
(635, 'Viti', 7, 'IN_USE', 'Reception', 'Viti', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 71),
(636, 'BP Machine', 1, 'IN_USE', 'Reception', 'Mashine ya kupima shinikizo la damu', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 71),
(637, 'Thermometer', 1, 'IN_USE', 'Reception', 'Kipima joto', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 71),
(638, 'Weighing Scale', 1, 'NOT_IN_USE', 'Reception', 'Mizani isiyotumika', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 71),
(639, 'Tray', 1, 'IN_USE', 'Reception', 'Trei', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 71),
(640, 'DTC Bucket', 2, 'IN_USE', 'Reception', 'Ndoo za DTC', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 71),
(641, 'Dust Bin', 1, 'IN_USE', 'Reception', 'Takataka', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 71),
(642, 'Bench', 5, 'IN_USE', 'Reception', 'Benchi', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 71),
(643, 'Plastic Cup', 12, 'IN_USE', 'Reception', 'Vikombe vya plastiki', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 71),
(644, 'Examination Bed', 1, 'IN_USE', 'Doctor\'s Room', 'Kitanda cha uchunguzi', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 70),
(645, 'Office Table', 1, 'IN_USE', 'Doctor\'s Room', 'Meza ya ofisi', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 70),
(646, 'Computer', 1, 'IN_USE', 'Doctor\'s Room', 'Kampyuta', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 70),
(647, 'Office Chair', 3, 'IN_USE', 'Doctor\'s Room', 'Viti vya ofisi', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 70),
(648, 'Cable', 1, 'IN_USE', 'Doctor\'s Room', 'Kamba', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 70),
(649, 'Stethoscope', 1, 'IN_USE', 'Doctor\'s Room', 'Stethoskopu', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 70),
(650, 'Dustbin', 1, 'IN_USE', 'Doctor\'s Room', 'Takataka', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 70),
(651, 'Fan', 1, 'IN_USE', 'Doctor\'s Room', 'Feni', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 70),
(652, 'Calculator', 1, 'IN_USE', 'Doctor\'s Room', 'Kikokotoo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 70),
(653, 'Sink', 1, 'IN_USE', 'Doctor\'s Room', 'Sinki', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 70),
(654, 'Otoscope (Not Working)', 1, 'NOT_IN_USE', 'Doctor\'s Room', 'Otoskopu isiyotumika', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 70),
(655, 'Aluminium Shelf', 1, 'IN_USE', 'Doctor\'s Room', 'Rafu ya aluminium', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 70),
(656, 'Microscope', 1, 'IN_USE', 'Laboratory', 'Mikroskopu', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 72),
(657, 'Table', 1, 'IN_USE', 'Laboratory', 'Meza', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 72),
(658, 'Chairs', 3, 'IN_USE', 'Laboratory', 'Viti', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 72),
(659, 'Centrifuge Machine', 1, 'IN_USE', 'Laboratory', 'Mashine ya sentrifuge', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 72),
(660, 'Computer', 1, 'IN_USE', 'Laboratory', 'Kampyuta', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 72),
(661, 'Decontamination Bucket', 7, 'IN_USE', 'Laboratory', 'Ndoo za kusafisha', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 72),
(662, 'Autoclave (Broken)', 2, 'BROKEN', 'Laboratory', 'Autoclave zilizoharibika', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 72),
(663, 'HB Machine', 1, 'IN_USE', 'Laboratory', 'Mashine ya HB', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 72),
(664, 'Glucoplus', 2, 'IN_USE', 'Laboratory', 'Glucoplus', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 72),
(665, 'ESR Stand', 1, 'IN_USE', 'Laboratory', 'Kisimamo cha ESR', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 72),
(666, 'Micropipette', 2, 'IN_USE', 'Laboratory', 'Mikropipeti', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 72),
(667, 'Test Tube Rack', 1, 'IN_USE', 'Laboratory', 'Kisimamo cha test tube', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 72),
(668, 'Sink', 3, 'IN_USE', 'Laboratory', 'Sinki', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 72),
(669, 'Extension Cable', 1, 'IN_USE', 'Laboratory', 'Kamba ya kuongeza umeme', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 72),
(670, 'Beaker', 2, 'IN_USE', 'Laboratory', 'Beaker', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 72),
(671, 'Brown Bottle', 3, 'IN_USE', 'Laboratory', 'Chupa za kahawia', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 72),
(672, 'Refrigerator', 1, 'IN_USE', 'Laboratory', 'Friji', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 72),
(673, 'Tray', 2, 'IN_USE', 'Laboratory', 'Trei', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 72),
(674, 'Incubator (Not Working)', 2, 'NOT_IN_USE', 'Laboratory', 'Incubator zisizotumika', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 72),
(675, 'Sand Bucket', 1, 'IN_USE', 'Laboratory', 'Ndoo ya mchanga', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 72),
(676, 'Trolly', 1, 'IN_USE', 'Dressing Room', 'Troli', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 70),
(677, 'Drum', 3, 'IN_USE', 'Dressing Room', 'Dramu', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 70),
(678, 'Sink', 1, 'IN_USE', 'Dressing Room', 'Sinki', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 70),
(679, 'Decontamination Bucket', 5, 'IN_USE', 'Dressing Room', 'Ndoo za kusafisha', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 70),
(680, 'Dust Bin', 3, 'IN_USE', 'Dressing Room', 'Takataka', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 70),
(681, 'Examination Bed', 1, 'IN_USE', 'Dressing Room', 'Kitanda cha uchunguzi', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 70),
(682, 'Chairs', 2, 'IN_USE', 'Dressing Room', 'Viti', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 70),
(683, 'Fan', 1, 'IN_USE', 'Dressing Room', 'Feni', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 70),
(684, 'Dust Bin', 3, 'IN_USE', 'Injection Room', 'Takataka', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 70),
(685, 'Chairs', 2, 'IN_USE', 'Injection Room', 'Viti', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 70),
(686, 'Tray', 1, 'IN_USE', 'Injection Room', 'Trei', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 70),
(687, 'Locker', 1, 'IN_USE', 'Injection Room', 'Kabati la kufungia', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 70),
(688, 'Examination Bed', 1, 'IN_USE', 'Injection Room', 'Kitanda cha uchunguzi', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 70),
(689, 'Table', 1, 'IN_USE', 'Injection Room', 'Meza', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 70),
(690, 'Autoclave (Not Working)', 1, 'NOT_IN_USE', 'Injection Room', 'Autoclave isiyotumika', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 70),
(691, 'Sterilization Machine', 1, 'IN_USE', 'Injection Room', 'Mashine ya kusafisha vifaa', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 70),
(692, 'Fridge', 1, 'IN_USE', 'Dispensing Room', 'Friji', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 70),
(693, 'Computer', 1, 'IN_USE', 'Dispensing Room', 'Kampyuta', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 70),
(694, 'Chairs', 2, 'IN_USE', 'Dispensing Room', 'Viti', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 70),
(695, 'Table', 2, 'IN_USE', 'Dispensing Room', 'Meza', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 70),
(696, 'Shelf', 1, 'IN_USE', 'Dispensing Room', 'Rafu', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 70),
(697, 'Calculator (Not Working)', 1, 'NOT_IN_USE', 'Dispensing Room', 'Kikokotoo kisichotumika', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 70),
(698, 'Internet Router (Not Working)', 1, 'NOT_IN_USE', 'Dispensing Room', 'Router isiyotumika', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 70),
(699, 'Dust Bin', 1, 'IN_USE', 'Dispensing Room', 'Takataka', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 70),
(700, 'Fan', 1, 'IN_USE', 'Dispensing Room', 'Feni', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 70),
(701, 'Electrical Cable', 1, 'IN_USE', 'Dispensing Room', 'Kamba ya umeme', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 70),
(702, 'Tray', 1, 'IN_USE', 'Dispensing Room', 'Trei', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 70),
(703, 'Shelf', 3, 'IN_USE', 'Store', 'Rafu', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 78),
(704, 'Computer (Broken)', 1, 'BROKEN', 'Store', 'Kampyuta iliyoharibika', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 78),
(705, 'Chair', 1, 'IN_USE', 'Store', 'Kiti', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 78),
(706, 'Table', 1, 'IN_USE', 'Store', 'Meza', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 78),
(707, 'BP Machine (Not Working)', 2, 'NOT_IN_USE', 'Store', 'Mashine za BP zisizotumika', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 78),
(708, 'Electrical Cable (Not Working)', 1, 'NOT_IN_USE', 'Store', 'Kamba ya umeme isiyotumika', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 78),
(709, 'Thermometer', 1, 'IN_USE', 'Store', 'Kipima joto', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 78),
(710, 'Dust Bin', 1, 'IN_USE', 'Store', 'Takataka', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 78),
(711, 'Punching Machine', 1, 'IN_USE', 'Store', 'Mashine ya kutoboa', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 78),
(712, 'Fan', 1, 'IN_USE', 'Store', 'Feni', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 78),
(713, 'Amburag', 1, 'IN_USE', 'Store', 'Amburag', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 78),
(714, 'Sink', 1, 'IN_USE', 'Female Ward', 'Sinki', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 73),
(715, 'Bed with Bed Sheets', 4, 'IN_USE', 'Female Ward', 'Vitanda vya wagonjwa wanawake', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 73),
(716, 'Mattress', 4, 'IN_USE', 'Female Ward', 'Magodoro', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 73),
(717, 'Pillow', 4, 'IN_USE', 'Female Ward', 'Mito', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 73),
(718, 'Table', 1, 'IN_USE', 'Female Ward', 'Meza', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 73),
(719, 'Lockers', 3, 'IN_USE', 'Female Ward', 'Kabati za kufungia', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 73),
(720, 'Drip Stand', 1, 'IN_USE', 'Female Ward', 'Kisimamo cha dripu', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 73),
(721, 'Dust Bin', 3, 'IN_USE', 'Female Ward', 'Takataka', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 73),
(722, 'Fan', 2, 'IN_USE', 'Female Ward', 'Feni', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 73),
(723, 'Cupboard', 1, 'IN_USE', 'Female Ward', 'Kabati', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 73),
(724, 'Safety Box', 1, 'IN_USE', 'Female Ward', 'Sanduku la usalama', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 73),
(725, 'Bed with Bed Sheets', 4, 'IN_USE', 'Male Ward', 'Vitanda vya wagonjwa wanaume', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 73),
(726, 'Mattress', 4, 'IN_USE', 'Male Ward', 'Magodoro', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 73),
(727, 'Wheel Chair (Broken)', 1, 'BROKEN', 'Male Ward', 'Kiti cha magurudumu kilichoharibika', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 73),
(728, 'Screen', 1, 'IN_USE', 'Male Ward', 'Screen', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 73),
(729, 'Drip Stand', 1, 'IN_USE', 'Male Ward', 'Kisimamo cha dripu', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 73),
(730, 'Lockers', 3, 'IN_USE', 'Male Ward', 'Kabati za kufungia', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 73),
(731, 'Dust Bin', 3, 'IN_USE', 'Male Ward', 'Takataka', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 73),
(732, 'Safety Box', 1, 'IN_USE', 'Male Ward', 'Sanduku la usalama', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 73),
(733, 'Fan', 2, 'IN_USE', 'Male Ward', 'Feni', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 73),
(734, 'Sink', 1, 'IN_USE', 'Male Toilet', 'Sinki', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 75),
(735, 'Water Tape', 2, 'IN_USE', 'Male Toilet', 'Koki za maji', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 75),
(736, 'Bucket', 2, 'IN_USE', 'Male Toilet', 'Ndoo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 75),
(737, 'Dust Bin', 1, 'IN_USE', 'Male Toilet', 'Takataka', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 75),
(738, 'Sink', 1, 'IN_USE', 'Female Toilet', 'Sinki', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 75),
(739, 'Water Tape', 2, 'IN_USE', 'Female Toilet', 'Koki za maji', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 75),
(740, 'Bucket', 2, 'IN_USE', 'Female Toilet', 'Ndoo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 75),
(741, 'Dust Bin', 1, 'IN_USE', 'Female Toilet', 'Takataka', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 75),
(742, 'Beseni', 1, 'IN_USE', 'Laundry', 'Beseni', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 74),
(743, 'Bed with Bed Sheets', 2, 'IN_USE', 'Children Ward', 'Vitanda vya watoto', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 73),
(744, 'Bucket', 2, 'IN_USE', 'Children Ward', 'Ndoo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 73),
(745, 'Dust Bin', 1, 'IN_USE', 'Children Ward', 'Takataka', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 73),
(746, 'Chairs', 4, 'IN_USE', 'Dining Hall', 'Viti', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 76),
(747, 'Table', 1, 'IN_USE', 'Dining Hall', 'Meza', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 76),
(748, 'Cupboard', 1, 'IN_USE', 'Dining Hall', 'Kabati', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 76),
(749, 'Lockers', 2, 'IN_USE', 'Dining Hall', 'Kabati za kufungia', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 76),
(750, 'Rice Cooker', 1, 'IN_USE', 'Dining Hall', 'Kifaa cha kupikia wali', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 76),
(751, 'Heater', 1, 'IN_USE', 'Dining Hall', 'Hita', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 76),
(752, 'Sink', 1, 'IN_USE', 'Dining Hall', 'Sinki', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 76),
(753, 'Mapazia', 1, 'IN_USE', 'Shule ya Awali - Stoo', 'Mapazia', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(754, 'Ndoo', 4, 'IN_USE', 'Shule ya Awali - Stoo', 'Ndoo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(755, 'Trei la Plastiki', 1, 'IN_USE', 'Shule ya Awali - Stoo', 'Trei la plastiki', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(756, 'Sanduku la Huduma ya Kwanza', 1, 'IN_USE', 'Ofisi ya Mwalimu Mkuu', 'Sanduku la huduma ya kwanza', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(757, 'Meza', 1, 'IN_USE', 'Ofisi ya Mwalimu Mkuu', 'Meza', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(758, 'Viti', 3, 'IN_USE', 'Ofisi ya Mwalimu Mkuu', 'Viti', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(759, 'Vitambaa vya Meza', 2, 'IN_USE', 'Ofisi ya Mwalimu Mkuu', 'Vitambaa vya kufunika meza', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(760, 'Kikotoleo', 1, 'IN_USE', 'Ofisi ya Mwalimu Mkuu', 'Kikotoleo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(761, 'Viti Vidogo', 55, 'IN_USE', 'Madarasa', 'Viti vidogo vya shule - 51 vinatumika, 4 vimevunjika', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(762, 'Meza Ndogo', 38, 'IN_USE', 'Madarasa', 'Meza ndogo - 36 zinatumika, 2 mbovu', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(763, 'Viti Vikubwa', 5, 'IN_USE', 'Madarasa', 'Viti vikubwa vya walimu', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(764, 'Magodoro', 6, 'IN_USE', 'Chumba cha Mapumziko', 'Magodoro', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(765, 'Bed Covers', 6, 'IN_USE', 'Chumba cha Mapumziko', 'Vitambaa vya kufunika vitanda', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(766, 'Mikeka', 5, 'IN_USE', 'Chumba cha Mapumziko', 'Mikeka', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(767, 'Mapazia', 3, 'IN_USE', 'Chumba cha Mapumziko', 'Mapazia', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(768, 'Majiko', 2, 'IN_USE', 'Jikoni la Shule', 'Majiko', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(769, 'Hot Pot', 4, 'IN_USE', 'Jikoni la Shule', 'Hot pot', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(770, 'Sahani za Bati', 55, 'IN_USE', 'Jikoni la Shule', 'Sahani za bati', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(771, 'Sahani za Plastiki', 7, 'IN_USE', 'Jikoni la Shule', 'Sahani za plastiki', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(772, 'Nyungo', 2, 'IN_USE', 'Jikoni la Shule', 'Nyungo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(773, 'Ndoo', 4, 'IN_USE', 'Jikoni la Shule', 'Ndoo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(774, 'Vijiko Vikubwa', 5, 'IN_USE', 'Jikoni la Shule', 'Vijiko vikubwa', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(775, 'Vijiko Vidogo', 60, 'IN_USE', 'Jikoni la Shule', 'Vijiko vidogo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(776, 'Vikombe Vikubwa', 4, 'IN_USE', 'Jikoni la Shule', 'Vikombe vikubwa', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(777, 'Vikombe Vidogo', 60, 'IN_USE', 'Jikoni la Shule', 'Vikombe vidogo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(778, 'Visu', 2, 'IN_USE', 'Jikoni la Shule', 'Visu', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(779, 'Sufuria - 4', 4, 'IN_USE', 'Jikoni la Shule', 'Sufuria kubwa', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(780, 'Sufuria Ndogo', 4, 'IN_USE', 'Jikoni la Shule', 'Sufuria ndogo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(781, 'Beseni', 4, 'IN_USE', 'Jikoni la Shule', 'Beseni', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(782, 'Mkeka', 1, 'IN_USE', 'Jikoni la Shule', 'Mkeka', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(783, 'Dust Bin', 1, 'IN_USE', 'Jikoni la Shule', 'Takataka', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(784, 'Mifuniko ya Sufuria', 3, 'IN_USE', 'Jikoni la Shule', 'Mifuniko ya sufuria', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(785, 'Miko', 2, 'IN_USE', 'Jikoni la Shule', 'Miko', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(786, 'Fagio za Nje', 2, 'IN_USE', 'Shule ya Awali', 'Fagio za kufagilia nje', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(787, 'Reki', 2, 'IN_USE', 'Shule ya Awali', 'Reki', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(788, 'Panga', 1, 'IN_USE', 'Shule ya Awali', 'Panga', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(789, 'Fyekeo', 1, 'IN_USE', 'Shule ya Awali', 'Fyekeo', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(790, 'Ndoo za Deki', 1, 'IN_USE', 'Shule ya Awali', 'Ndoo za deki', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(791, 'Fagio za Ndani', 2, 'IN_USE', 'Shule ya Awali', 'Fagio za kufagilia ndani', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(792, 'Squeezer', 1, 'IN_USE', 'Shule ya Awali', 'Kifaa cha kukamulia maji', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(793, 'Jembe', 1, 'IN_USE', 'Shule ya Awali', 'Jembe', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(794, 'Chepe', 1, 'IN_USE', 'Shule ya Awali', 'Chepe', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(795, 'Mkasi wa Maua', 1, 'IN_USE', 'Shule ya Awali', 'Mkasi wa kukatia maua', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(796, 'Bembea', 7, 'IN_USE', 'Shule ya Awali', 'Bembea', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(797, 'Mabenchi', 15, 'IN_USE', 'Shule ya Awali', 'Mabenchi ya nje', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(798, 'Dust Bin', 2, 'IN_USE', 'Shule ya Awali', 'Takataka', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(799, 'Toroli', 1, 'IN_USE', 'Shule ya Awali', 'Toroli', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(800, 'Ndoo za Kunawia Mikono', 2, 'IN_USE', 'Shule ya Awali', 'Ndoo za kuoshea mikono', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 77),
(801, 'Ukuni', 1, 'IN_USE', 'Ukuni', 'Shamba la Ukuni - hekari', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 79),
(802, 'Nzole', 10, 'IN_USE', 'Nzole', 'Shamba la Nzole - hekari 10', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 79),
(803, 'Epifania - Parokiani', 8, 'IN_USE', 'Epifania', 'Shamba la Epifania parokiani - hekari 8', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 79),
(804, 'Vyoo vya Parokia', 2, 'IN_USE', 'Parokiani', 'Vyoo vya umma vya parokia', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 80),
(805, 'Gari RAV 4', 1, 'IN_USE', 'Parokiani', 'Gari la parokia - RAV 4', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 80),
(806, 'Fremu za Biashara', 6, 'IN_USE', 'Parokiani', 'Fremu za biashara - 5 zinatumika, 1 haijakamilika', '2026-07-03', '2026-07-03 15:08:30.000000', '2026-07-03 15:08:30.000000', 80);

-- --------------------------------------------------------

--
-- Table structure for table `matukio_event`
--

CREATE TABLE `matukio_event` (
  `id` bigint(20) NOT NULL,
  `name` varchar(200) NOT NULL,
  `date` date NOT NULL,
  `start_time` time(6) NOT NULL,
  `end_time` time(6) NOT NULL,
  `location` varchar(200) NOT NULL,
  `description` longtext NOT NULL,
  `requires_security` tinyint(1) NOT NULL,
  `police_letter_sent` tinyint(1) NOT NULL,
  `police_response` longtext NOT NULL,
  `request_date` date NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `matukio_event`
--

INSERT INTO `matukio_event` (`id`, `name`, `date`, `start_time`, `end_time`, `location`, `description`, `requires_security`, `police_letter_sent`, `police_response`, `request_date`, `created_at`, `updated_at`) VALUES
(2, 'Accountancy', '2026-06-11', '12:02:00.000000', '13:02:00.000000', 'tabora', 'bbbbbb', 0, 0, '', '2026-06-11', '2026-06-11 09:02:35.000000', '2026-06-11 09:44:00.000000'),
(3, 'Accountancy', '2026-06-11', '12:02:00.000000', '23:02:00.000000', 'tabora', 'mmmm', 0, 1, '', '2026-06-11', '2026-06-11 09:03:14.000000', '2026-06-11 09:03:14.000000'),
(4, 'Accountancy', '2026-06-11', '23:06:00.000000', '23:04:00.000000', 'tabora', 'mmmmm', 0, 1, '', '2026-06-11', '2026-06-11 09:07:09.000000', '2026-06-11 11:02:05.000000');

-- --------------------------------------------------------

--
-- Table structure for table `wafanyakazi_adminhod`
--

CREATE TABLE `wafanyakazi_adminhod` (
  `id` bigint(20) NOT NULL,
  `phone_number` varchar(15) NOT NULL,
  `bio` longtext NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `user_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `wafanyakazi_customuser`
--

CREATE TABLE `wafanyakazi_customuser` (
  `id` bigint(20) NOT NULL,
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
  `user_type` varchar(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `wafanyakazi_customuser`
--

INSERT INTO `wafanyakazi_customuser` (`id`, `password`, `last_login`, `is_superuser`, `username`, `first_name`, `last_name`, `email`, `is_staff`, `is_active`, `date_joined`, `user_type`) VALUES
(1, '$2y$10$Nu40x9KSUe1LSjt69DzHp.vtJSVmxNhmutOd21ItBvQFdX9TcqAL.', '2026-06-12 13:23:12.000000', 1, 'admin', '', '', 'admin@gmail.com', 1, 0, '2026-06-09 20:26:38.000000', 'ADMIN'),
(2, 'pbkdf2_sha256$1200000$sMBg9BJ38K95thkIP4ljOK$RrAxr/NkX9fcu4dnecT3O9v0MO4x5OrzPLoRXQPtKdg=', '2026-08-27 23:14:08.000000', 0, 'admin123', 'mrisho', 'jumanne', 'idrisa@gmail.com', 0, 1, '2026-06-11 13:48:36.000000', 'STAFF'),
(4, 'pbkdf2_sha256$1200000$GPrbwvicD2Es43KcI2dF57$2nePQasKwBgdFQrwrkUBLLVO48Ehq/0urg6X1PTSEg0=', '2026-08-29 20:33:19.000000', 0, 'fundi2', 'Adelina', 'Kanisio', 'mrishohamisi2348@gmail.com', 0, 1, '2026-08-25 21:22:05.000000', 'MEMBER'),
(7, 'pbkdf2_sha256$1200000$YNcaTBfXFsaHzMZTehUjNM$dm+C/e8QJAYW6qgespGzoyS2LzqPYLAt4nMoci51vx8=', '2026-08-25 21:54:04.000000', 0, 'zuberiranga', 'zubera', 'riranga', 'riranga@gmail.com', 0, 1, '2026-08-25 21:28:55.000000', 'COMMUNITY_LEADER'),
(8, 'pbkdf2_sha256$1200000$jHS6X8VO4C1iHaM17fYUgK$0H2/+STy979ZScgMG7lHpU17hhNaatrMhSl8eXYphYc=', NULL, 0, 'shafour', 'jumanne', 'hamisi', 'jacob@gmail.com', 0, 1, '2026-08-25 21:30:43.000000', 'STAFF'),
(11, 'pbkdf2_sha256$1200000$l6yAo4lgB5c653igclqwKW$oeiIM1/LWBZlL3WlXtIobRwqnc1UXVOfqGN8Z+iAzBs=', '2026-08-29 20:45:12.000000', 0, 'julius', 'mrisho', 'zuberiranga', 'julius@gmail.com', 0, 1, '2026-08-25 21:38:41.000000', 'STAFF'),
(12, 'pbkdf2_sha256$1200000$J8cMAU98WYFwzXD90Vz9F4$wL3U2F3qPAu1Eh47hVXWdWjsqXfhFW1eh/6oOvCEWRQ=', NULL, 0, 'ayman ', 'juma2222', 'zakayo33', 'jacob44@gmail.com', 0, 1, '2026-08-25 21:39:39.000000', 'ADMIN'),
(18, 'pbkdf2_sha256$1200000$1nbT2cSgKZm3mQhoEkAutS$868bi/1pv+rzm7eigd1BnlaFf12zjqM0QS/iPNa450I=', '2026-08-29 19:23:46.000000', 0, 'fundi334', 'Alex', 'Jumbo', 'idrisa555@gmail.com', 0, 1, '2026-08-27 21:48:08.000000', 'COMMUNITY_LEADER'),
(21, 'pbkdf2_sha256$1200000$dOoCrmIPknr3qBhgbvN33B$TKCOwF/LXxrzvdoGpzzSccm3w4Ax4U3dZruzkueMYI0=', '2026-08-29 20:21:26.000000', 1, 'mrisho', '', '', 'mrisho@gmail.com', 1, 1, '2026-08-27 22:12:46.000000', 'ADMIN'),
(24, 'pbkdf2_sha256$1200000$dwhiCwbavLvEzLisKHssgQ$Isj3j8fBGcuU/33vRS/UGShB4OQ5SPJamtQvDMCovn8=', NULL, 0, 'mrisho444', 'Agness', 'Nkingwa', 'mrishohamisi2348@gmail.com', 0, 1, '2026-08-27 22:26:54.000000', 'STAFF'),
(29, 'pbkdf2_sha256$1200000$BSpZkxYeLiqQcu9GyYF45f$EclD4F46NMWyX1+inv0xWPQTLoMpaYUCmsWL6kSQFMA=', NULL, 0, 'mrisho33', 'Adelina', 'Kanisio', 'mrishohamisi234@gmail.com', 0, 1, '2026-08-29 20:31:29.000000', 'ADMIN');

-- --------------------------------------------------------

--
-- Table structure for table `wafanyakazi_customuser_groups`
--

CREATE TABLE `wafanyakazi_customuser_groups` (
  `id` bigint(20) NOT NULL,
  `customuser_id` bigint(20) NOT NULL,
  `group_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `wafanyakazi_customuser_user_permissions`
--

CREATE TABLE `wafanyakazi_customuser_user_permissions` (
  `id` bigint(20) NOT NULL,
  `customuser_id` bigint(20) NOT NULL,
  `permission_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `wafanyakazi_staff`
--

CREATE TABLE `wafanyakazi_staff` (
  `id` bigint(20) NOT NULL,
  `position` varchar(20) NOT NULL,
  `start_date` date NOT NULL,
  `salary` decimal(10,2) NOT NULL,
  `phone` varchar(15) NOT NULL,
  `contract_file` varchar(100) NOT NULL,
  `notes` longtext NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `user_id` bigint(20) DEFAULT NULL,
  `middle_name` varchar(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `wafanyakazi_staff`
--

INSERT INTO `wafanyakazi_staff` (`id`, `position`, `start_date`, `salary`, `phone`, `contract_file`, `notes`, `created_at`, `updated_at`, `user_id`, `middle_name`) VALUES
(1, 'ACCOUNTANT', '2026-06-11', 1000.00, '0785168657', '', '', '2026-06-11 13:48:37.000000', '2026-06-11 13:58:10.000000', 2, 'Mrisho'),
(2, 'COOK', '2026-08-26', 40000.00, '', '', '', '2026-08-25 21:30:44.000000', '2026-08-25 21:30:44.000000', 8, 'ally'),
(3, 'COOK', '2026-08-26', 0.00, '', '', '', '2026-08-25 21:38:42.000000', '2026-08-25 21:38:42.000000', 11, ''),
(4, 'SECRETARY', '2026-08-26', 0.00, '', '', '', '2026-08-25 22:05:46.000000', '2026-08-25 22:05:46.000000', NULL, ''),
(5, 'SECRETARY', '2026-08-28', 0.00, '', '', '', '2026-08-27 22:19:37.000000', '2026-08-27 22:19:37.000000', NULL, 'Staff'),
(6, 'SECRETARY', '2026-08-28', 0.00, '', '', '', '2026-08-27 22:25:43.000000', '2026-08-27 22:25:43.000000', NULL, 'Staff'),
(7, 'SECURITY_GUARD', '2026-08-28', 30000.00, '0657315955', '', '', '2026-08-27 22:26:55.000000', '2026-08-27 22:44:55.000000', 24, 'jumanne'),
(8, 'SECRETARY', '2026-08-28', 0.00, '', '', '', '2026-08-27 22:30:14.000000', '2026-08-27 22:30:14.000000', NULL, 'Smoke'),
(9, 'SECRETARY', '2026-08-28', 0.00, '', '', '', '2026-08-27 22:30:28.000000', '2026-08-27 22:30:28.000000', NULL, 'Smoke');

-- --------------------------------------------------------

--
-- Table structure for table `wanajumuiya_attendance`
--

CREATE TABLE `wanajumuiya_attendance` (
  `id` bigint(20) NOT NULL,
  `record_type` varchar(10) NOT NULL,
  `date` date NOT NULL,
  `present` tinyint(1) NOT NULL,
  `remarks` longtext NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `member_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `wanajumuiya_community`
--

CREATE TABLE `wanajumuiya_community` (
  `id` bigint(20) NOT NULL,
  `name` varchar(100) NOT NULL,
  `description` longtext NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `zone_id` bigint(20) DEFAULT NULL,
  `leader_id` bigint(20) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `wanajumuiya_community`
--

INSERT INTO `wanajumuiya_community` (`id`, `name`, `description`, `created_at`, `updated_at`, `zone_id`, `leader_id`) VALUES
(21, 'Mt. Monica', 'Community of St. Monica', '2026-07-03 14:25:01.000000', '2026-07-03 14:25:01.000000', 7, NULL),
(22, 'Mt. Karoli Lwanga', 'Community of St. Charles Lwanga', '2026-07-03 14:25:01.000000', '2026-07-03 14:25:01.000000', 7, NULL),
(23, 'Mt. Kizito', 'Community of St. Kizito', '2026-07-03 14:25:01.000000', '2026-07-03 14:25:01.000000', 7, NULL),
(24, 'Mt. Mathias Mulumba', 'Community of St. Mathias Mulumba', '2026-07-03 14:25:01.000000', '2026-07-03 14:25:01.000000', 7, NULL),
(25, 'Mt. Yohane Mbatizaji', 'Community of St. John the Baptist', '2026-07-03 14:25:01.000000', '2026-07-03 14:25:01.000000', 7, NULL),
(26, 'Mt. Agatha', 'Community of St. Agatha', '2026-07-03 14:25:01.000000', '2026-07-03 14:25:01.000000', 8, 18),
(27, 'Mt. Anna', 'Community of St. Anne', '2026-07-03 14:25:01.000000', '2026-07-03 14:25:01.000000', 8, NULL),
(28, 'Mt. Francisca wa Asizi', 'Community of St. Francis of Assisi', '2026-07-03 14:25:01.000000', '2026-07-03 14:25:01.000000', 8, NULL),
(29, 'Mt. Stefano', 'Community of St. Stephen', '2026-07-03 14:25:01.000000', '2026-07-03 14:25:01.000000', 8, NULL),
(30, 'Mt. Monica', 'Community of St. Monica - Benedict Zone', '2026-07-03 14:25:01.000000', '2026-07-03 14:25:01.000000', 8, NULL),
(31, 'Mt. Melkiori', 'Community of St. Melchior', '2026-07-03 14:25:01.000000', '2026-07-03 14:25:01.000000', 9, NULL),
(32, 'Mt. Theresia Mtoto Yesu', 'Community of St. Therese of the Child Jesus', '2026-07-03 14:25:01.000000', '2026-07-03 14:25:01.000000', 9, NULL),
(33, 'Mt. Yuda Thadei', 'Community of St. Jude Thaddeus', '2026-07-03 14:25:01.000000', '2026-07-03 14:25:01.000000', 9, NULL),
(34, 'Mt. Viwawa (Don Bosco)', 'Community for Youth - Don Bosco', '2026-07-03 14:25:01.000000', '2026-07-03 14:25:01.000000', 9, NULL),
(35, 'Mt. Andrea Kagwa', 'Community of St. Andrew Kagwa', '2026-07-03 14:25:01.000000', '2026-07-03 14:25:01.000000', 10, NULL),
(36, 'Mt. Baltazari', 'Community of St. Balthazar', '2026-07-03 14:25:01.000000', '2026-07-03 14:25:01.000000', 10, NULL),
(37, 'Mt. Inyasi', 'Community of St. Ignatius', '2026-07-03 14:25:01.000000', '2026-07-03 14:25:01.000000', 10, NULL),
(38, 'Mt. Gaspar', 'Community of St. Gaspar', '2026-07-03 14:25:01.000000', '2026-07-03 14:25:01.000000', 10, NULL);

-- --------------------------------------------------------

--
-- Table structure for table `wanajumuiya_household`
--

CREATE TABLE `wanajumuiya_household` (
  `id` bigint(20) NOT NULL,
  `head_of_household` varchar(200) NOT NULL,
  `address` longtext NOT NULL,
  `number_of_family_members` int(11) NOT NULL,
  `remarks` longtext NOT NULL,
  `registration_date` date NOT NULL,
  `phone` varchar(15) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `community_id` bigint(20) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `wanajumuiya_household`
--

INSERT INTO `wanajumuiya_household` (`id`, `head_of_household`, `address`, `number_of_family_members`, `remarks`, `registration_date`, `phone`, `created_at`, `updated_at`, `community_id`) VALUES
(17, 'James Manyama', 'Bagamoyo, Epifania Parish', 4, '', '2025-01-15', '0715480970', '2026-07-03 14:29:12.000000', '2026-07-03 14:29:12.000000', 21),
(18, 'Agnes Manyama', 'Bagamoyo, Epifania Parish', 3, '', '2025-01-15', '0715480970', '2026-07-03 14:29:12.000000', '2026-07-03 14:29:12.000000', 21),
(19, 'Peter Luambano', 'Bagamoyo, Epifania Parish', 5, '', '2025-02-01', '0714454209', '2026-07-03 14:29:12.000000', '2026-07-03 14:29:12.000000', 22),
(20, 'Sospeter Janga', 'Bagamoyo, Epifania Parish', 3, '', '2025-02-10', '0787520800', '2026-07-03 14:29:12.000000', '2026-07-03 14:29:12.000000', 33),
(21, 'Alphonce Amuli', 'Bagamoyo, Epifania Parish', 4, '', '2025-02-10', '0787520800', '2026-07-03 14:29:12.000000', '2026-07-03 14:29:12.000000', 33),
(22, 'Mary Kisima', 'Bagamoyo, Epifania Parish', 4, '', '2025-03-01', '0652758811', '2026-07-03 14:29:12.000000', '2026-07-03 14:29:12.000000', 22),
(23, 'Innocent Lyimo', 'Bagamoyo, Epifania Parish', 3, '', '2025-03-01', '0754981581', '2026-07-03 14:29:12.000000', '2026-07-03 14:29:12.000000', 22),
(24, 'Hubert Chuwa', 'Bagamoyo, Epifania Parish', 5, '', '2025-03-15', '0786192942', '2026-07-03 14:29:12.000000', '2026-08-28 20:48:57.000000', 26),
(25, 'Magreth Joseph', 'Bagamoyo, Epifania Parish', 4, '', '2025-03-15', '0658785298', '2026-07-03 14:29:12.000000', '2026-08-28 20:43:40.000000', 26),
(26, 'Gervase Justine', 'Bagamoyo, Epifania Parish', 3, '', '2025-04-01', '', '2026-07-03 14:29:12.000000', '2026-07-03 14:29:12.000000', 25),
(27, 'Reskat Mizambwa', 'Bagamoyo, Epifania Parish', 2, '', '2025-04-01', '0712537622', '2026-07-03 14:29:12.000000', '2026-07-03 14:29:12.000000', 25),
(28, 'William Kadelia', 'Bagamoyo, Epifania Parish', 5, '', '2025-04-15', '0784767740', '2026-07-03 14:29:12.000000', '2026-07-03 14:29:12.000000', 24),
(29, 'Elias M. Kisiga', 'Bagamoyo, Epifania Parish', 4, '', '2025-05-01', '0763706214', '2026-07-03 14:29:12.000000', '2026-08-28 20:43:57.000000', 29),
(30, 'Paulo Ndomba', 'Bagamoyo, Epifania Parish', 3, '', '2025-05-01', '0715398567', '2026-07-03 14:29:12.000000', '2026-07-03 14:29:12.000000', 27),
(31, 'Sosthene Kisima', 'Bagamoyo, Epifania Parish', 4, '', '2025-05-15', '', '2026-07-03 14:29:12.000000', '2026-07-03 14:29:12.000000', 33),
(32, 'jems jailosi musa', 'Katika ulimwengu wa fasihi, anuani ni sehemu muhimu inayoweza kuashiria maudhui, mtindo, au hisia zinazokusudiwa. Anuani inaweza kuwa na nguvu kubwa katika kuvutia wasomaji na kuwasilisha ujumbe wa mwandishi.\r\n\r\nKatika kuandika anuani, ni vyema kuzingatia mambo yafuatayo:\r\n\r\n1. Ufafanuzi wa Maudhui: Anuani inapaswa kuakisi maudhui ya kazi. Inapaswa kuwa wazi na kueleweka, ili wasomaji waweze kupata picha ya kile kitakachofuata.\r\n\r\n2. Mtindo wa Kipekee: Anuani inaweza kuwa na mtindo wa kipekee unaoendana na sauti ya mwandishi. Hii inaweza kujumuisha matumizi ya lugha ya kisasa, methali, au hata lugha ya kiswahili ya kisasa.\r\n\r\n3. Kuvutia Wasomaji: Anuani inapaswa kuwa na mvuto ili kuvutia wasomaji. Hii inaweza kufanywa kwa kutumia maswali, taswira, au hata kauli mbiu zinazoweza kuwafanya wasomaji kutaka kujua zaidi.\r\n\r\n4. Ujumbe wa Kijamii au Kihisia: Anuani inaweza pia kuwasilisha ujumbe wa kijamii au kihisia. Hii inaweza kuwa njia nzuri ya kuhamasisha wasomaji kufikiri au kuchukua hatua.\r\n\r\nKwa hivyo, anuani ni sehemu muhimu ya kazi yoyote ya fasihi, na inapaswa kuandikwa kwa makini ili kuweza kuwasilisha ujumbe wa mwandishi kwa ufanisi.', 1, 'Katika ulimwengu wa kisasa, maelezo ni muhimu sana. Yanatoa mwanga juu ya mada mbalimbali, kuanzia sayansi na teknolojia hadi sanaa na utamaduni. Maelezo yanaweza kuwa katika mfumo wa maandiko, picha, au hata video, na yanatumika katika nyanja nyingi kama elimu, biashara, na burudani.\r\n\r\nKatika elimu, maelezo husaidia wanafunzi kuelewa dhana ngumu kwa njia rahisi. Katika biashara, maelezo yanaweza kusaidia wateja kufanya maamuzi sahihi kuhusu bidhaa au huduma. Aidha, katika ulimwengu wa mitandao ya kijamii, maelezo yanatumika kuwasiliana na kufikisha ujumbe kwa haraka na kwa ufanisi.\r\n\r\nKwa hivyo, ni muhimu kuelewa jinsi ya kutoa na kupokea maelezo kwa njia inayofaa ili kufanikisha malengo yetu.', '2026-08-27', '+255785168657', '2026-08-28 20:42:54.000000', '2026-08-28 20:49:13.000000', 26);

-- --------------------------------------------------------

--
-- Table structure for table `wanajumuiya_member`
--

CREATE TABLE `wanajumuiya_member` (
  `id` bigint(20) NOT NULL,
  `christian_name` varchar(200) NOT NULL,
  `family_name` varchar(200) NOT NULL,
  `gender` varchar(1) NOT NULL,
  `date_of_birth` date DEFAULT NULL,
  `phone` varchar(15) NOT NULL,
  `role_in_household` varchar(10) NOT NULL,
  `is_baptized` tinyint(1) NOT NULL,
  `has_first_communion` tinyint(1) NOT NULL,
  `is_confirmed` tinyint(1) NOT NULL,
  `is_married` tinyint(1) NOT NULL,
  `is_apostolate_member` tinyint(1) NOT NULL,
  `notes` longtext NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `household_id` bigint(20) NOT NULL,
  `age` int(10) UNSIGNED DEFAULT NULL,
  `card_number` varchar(20) NOT NULL,
  `user_id` bigint(20) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `wanajumuiya_member`
--

INSERT INTO `wanajumuiya_member` (`id`, `christian_name`, `family_name`, `gender`, `date_of_birth`, `phone`, `role_in_household`, `is_baptized`, `has_first_communion`, `is_confirmed`, `is_married`, `is_apostolate_member`, `notes`, `created_at`, `updated_at`, `household_id`, `age`, `card_number`, `user_id`) VALUES
(35, 'James', 'Manyama', 'M', '1970-06-15', '0715480970', 'HEAD', 1, 1, 1, 1, 1, 'Parish Chairman', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 17, NULL, '', NULL),
(36, 'Agness', 'Nkingwa', 'F', '1975-03-20', '0754480970', 'SPOUSE', 1, 1, 1, 1, 1, 'Parish Treasurer', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 17, NULL, '', 24),
(37, 'Digna', 'Kapufi', 'F', '2005-08-14', '', 'CHILD', 1, 0, 0, 0, 0, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 17, NULL, '', NULL),
(38, 'Judith', 'Lugusi', 'F', '2008-02-20', '', 'CHILD', 1, 0, 0, 0, 0, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 17, NULL, '', NULL),
(39, 'Agnes', 'Manyama', 'F', '1975-03-20', '0754480970', 'HEAD', 1, 1, 1, 1, 1, 'Parish Treasurer', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 18, NULL, '', NULL),
(40, 'Peter', 'Luambano', 'M', '1965-08-10', '0714454209', 'HEAD', 1, 1, 1, 1, 1, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 19, NULL, '', NULL),
(41, 'Mary', 'Luambano', 'F', '1968-12-05', '', 'SPOUSE', 1, 1, 1, 1, 1, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 19, NULL, '', NULL),
(42, 'Grace', 'Luambano', 'F', '1995-04-12', '', 'CHILD', 1, 1, 1, 0, 1, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 19, NULL, '', NULL),
(43, 'Saverina', 'Barongo', 'F', '1997-12-13', '', 'CHILD', 1, 0, 0, 0, 0, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 19, NULL, '', NULL),
(44, 'Sofia', 'Mlengule', 'F', '1993-07-04', '', 'CHILD', 1, 1, 1, 0, 1, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 19, NULL, '', NULL),
(45, 'Geogatha', 'Gaspar', 'F', '1995-09-21', '', 'CHILD', 1, 1, 1, 0, 1, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 19, NULL, '', NULL),
(46, 'Dorcas', 'Mathew', 'F', '2003-01-07', '', 'CHILD', 1, 0, 0, 0, 0, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 19, NULL, '', NULL),
(47, 'Mathew', 'Maliya', 'M', '2001-05-29', '', 'CHILD', 1, 0, 0, 0, 0, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 19, NULL, '', NULL),
(48, 'Sospeter', 'Janga', 'M', '1980-07-22', '0787520800', 'HEAD', 1, 1, 1, 1, 1, 'Community Chairman', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 20, NULL, '', NULL),
(49, 'Anna', 'Janga', 'F', '1982-11-15', '', 'SPOUSE', 1, 1, 1, 1, 1, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 20, NULL, '', NULL),
(50, 'Alex', 'Mogela', 'M', '2000-12-01', '', 'CHILD', 1, 0, 0, 0, 0, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 20, NULL, '', NULL),
(51, 'Alphonce', 'Amuli', 'M', '1978-11-30', '0787520800', 'HEAD', 1, 1, 1, 1, 1, 'Community Secretary', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 21, NULL, '', NULL),
(52, 'Franco', 'Zemba', 'M', '2007-05-05', '', 'CHILD', 1, 0, 0, 0, 0, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 21, NULL, '', NULL),
(53, 'Esther', 'Mwaya', 'F', '2008-09-18', '', 'CHILD', 1, 0, 0, 0, 0, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 21, NULL, '', NULL),
(54, 'Michael', 'Mduma', 'M', '2006-11-02', '', 'CHILD', 1, 0, 0, 0, 0, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 21, NULL, '', NULL),
(55, 'Rahel', 'Mngara', 'F', '2005-08-19', '', 'CHILD', 1, 0, 0, 0, 0, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 21, NULL, '', NULL),
(56, 'Mary', 'Kisima', 'F', '1972-09-14', '0652758811', 'HEAD', 1, 1, 1, 1, 1, 'Community Chairperson', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 22, NULL, '', NULL),
(57, 'Mathias', 'Kisima', 'M', '1970-01-10', '', 'SPOUSE', 1, 1, 1, 1, 1, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 22, NULL, '', NULL),
(58, 'Mary Paul', 'Kisima', 'F', '2006-03-10', '', 'CHILD', 1, 0, 0, 0, 0, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 22, NULL, '', NULL),
(59, 'Benno', 'Nzowa', 'M', '2009-07-30', '', 'CHILD', 1, 0, 0, 0, 0, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 22, NULL, '', NULL),
(60, 'Mery', 'Maganga', 'F', '2004-04-22', '', 'CHILD', 1, 0, 0, 0, 0, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 22, NULL, '', NULL),
(61, 'Innocent', 'Lyimo', 'M', '1970-05-25', '0754981581', 'HEAD', 1, 1, 1, 1, 1, 'Community Secretary', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 23, NULL, '', NULL),
(62, 'Salome', 'Lyimo', 'F', '1972-08-14', '', 'SPOUSE', 1, 1, 1, 1, 1, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 23, NULL, '', NULL),
(63, 'Calista', 'Muhaganya', 'F', '2002-06-25', '', 'CHILD', 1, 0, 0, 0, 0, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 23, NULL, '', NULL),
(64, 'Castor', 'Muhaganya', 'M', '2003-10-15', '', 'CHILD', 1, 0, 0, 0, 0, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 23, NULL, '', NULL),
(65, 'Hubert', 'Chuwa', 'M', '1968-02-18', '0786192942', 'HEAD', 1, 1, 1, 1, 1, 'Community Chairman', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 24, NULL, '', NULL),
(66, 'Mary', 'Chuwa', 'F', '1970-07-25', '', 'SPOUSE', 1, 1, 1, 1, 1, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 24, NULL, '', NULL),
(67, 'John', 'Chuwa', 'M', '1995-03-12', '', 'CHILD', 1, 1, 1, 0, 1, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 24, NULL, '', NULL),
(68, 'Gift', 'Chuwa', 'F', '1998-09-08', '', 'CHILD', 1, 1, 0, 0, 0, '', '2026-07-03 14:33:18.000000', '2026-08-29 07:01:41.000000', 24, NULL, '', NULL),
(69, 'Magreth', 'Joseph', 'F', '1973-07-08', '0658785298', 'HEAD', 1, 1, 1, 1, 1, 'Community Secretary', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 25, NULL, '', NULL),
(71, 'Gervase', 'Justine', 'M', '1975-10-03', '', 'HEAD', 1, 1, 1, 1, 1, 'Community Chairman', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 26, NULL, '', NULL),
(72, 'Scholastica', 'John', 'F', '1977-05-18', '', 'SPOUSE', 1, 1, 1, 1, 1, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 26, NULL, '', NULL),
(73, 'George', 'Wasira', 'M', '2005-12-01', '', 'CHILD', 1, 0, 0, 0, 0, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 26, NULL, '', NULL),
(74, 'Reskat', 'Mizambwa', 'F', '1980-04-17', '0712537622', 'HEAD', 1, 1, 1, 1, 1, 'Community Secretary', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 27, NULL, '', NULL),
(75, 'Revokatus', 'Kadama', 'M', '1978-08-22', '', 'SPOUSE', 1, 1, 1, 1, 1, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 27, NULL, '', NULL),
(76, 'Monica', 'Sikale', 'F', '2004-06-14', '', 'CHILD', 1, 0, 0, 0, 0, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 27, NULL, '', NULL),
(77, 'William', 'Kadelia', 'M', '1969-06-12', '0784767740', 'HEAD', 1, 1, 1, 1, 1, 'Community Chairman', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 28, NULL, '', NULL),
(78, 'Sophia', 'Samson', 'F', '1971-10-05', '', 'SPOUSE', 1, 1, 1, 1, 1, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 28, NULL, '', NULL),
(79, 'Chrispin', 'Mbilinyi', 'M', '1998-03-19', '', 'CHILD', 1, 1, 1, 0, 1, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 28, NULL, '', NULL),
(80, 'Alphonce', 'Mbilinyi', 'M', '2000-07-09', '', 'CHILD', 1, 0, 0, 0, 0, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 28, NULL, '', NULL),
(81, 'Catherine', 'Kizigo', 'F', '2002-11-25', '', 'CHILD', 1, 0, 0, 0, 0, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 28, NULL, '', NULL),
(82, 'Elias M.', 'Kisiga', 'M', '1982-03-09', '0763706214', 'HEAD', 1, 1, 1, 1, 1, 'Parish Chairman', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 29, NULL, '', NULL),
(83, 'Tekla', 'Chembe', 'F', '1984-07-15', '', 'SPOUSE', 1, 1, 1, 1, 1, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 29, NULL, '', NULL),
(84, 'Angel', 'Augustino', 'M', '2006-09-01', '', 'CHILD', 1, 0, 0, 0, 0, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 29, NULL, '', NULL),
(85, 'Lucy', 'Paul', 'F', '2008-12-20', '', 'CHILD', 1, 0, 0, 0, 0, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 29, NULL, '', NULL),
(86, 'Paulo', 'Ndomba', 'M', '1975-11-27', '0715398567', 'HEAD', 1, 1, 1, 1, 1, 'Assistant Chairman', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 30, NULL, '', NULL),
(87, 'Oliva', 'Paulo', 'F', '1977-03-10', '', 'SPOUSE', 1, 1, 1, 1, 1, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 30, NULL, '', NULL),
(88, 'Silvester', 'Kavunjika', 'M', '2005-06-18', '', 'CHILD', 1, 0, 0, 0, 0, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 30, NULL, '', NULL),
(89, 'Pudensia', 'Mseja', 'F', '2007-09-22', '', 'CHILD', 1, 0, 0, 0, 0, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 30, NULL, '', NULL),
(90, 'Veronica', 'Wilfred', 'F', '2009-11-30', '', 'CHILD', 1, 0, 0, 0, 0, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 30, NULL, '', NULL),
(91, 'Sosthene', 'Kisima', 'M', '1975-05-15', '', 'HEAD', 1, 1, 1, 1, 1, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 31, NULL, '', NULL),
(92, 'Maria', 'Kisima', 'F', '1977-09-28', '', 'SPOUSE', 1, 1, 1, 1, 1, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 31, NULL, '', NULL),
(93, 'Yusta', 'Joseph', 'F', '2004-02-14', '', 'CHILD', 1, 0, 0, 0, 0, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 31, NULL, '', NULL),
(94, 'Dismas', 'Kanisio', 'M', '2006-07-08', '', 'CHILD', 1, 0, 0, 0, 0, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 31, NULL, '', NULL),
(95, 'Adelina', 'Kanisio', 'F', '2008-10-25', '', 'CHILD', 1, 0, 0, 0, 0, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 31, NULL, '', 4),
(96, 'Cosmas', 'Kanisio', 'M', '2010-04-12', '', 'CHILD', 1, 0, 0, 0, 0, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 31, NULL, '', NULL),
(97, 'Dr. Alphonze', 'Amuli', 'M', '1975-01-15', '0787520800', 'OTHER', 1, 1, 1, 1, 1, 'Doctor', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 21, NULL, '', NULL),
(98, 'Gerald', 'Kasege', 'M', '1968-12-01', '', 'OTHER', 1, 1, 1, 1, 1, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 17, NULL, '', NULL),
(99, 'Marcelline', 'Chuwa', 'F', '1965-06-20', '0784787909', 'OTHER', 1, 1, 1, 1, 1, 'Community Member', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 24, NULL, '', NULL),
(100, 'Christa', 'Komba', 'F', '1970-04-15', '0658882748', 'OTHER', 1, 1, 1, 1, 1, 'Community Treasurer', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 17, NULL, '', NULL),
(101, 'Martine', 'Mbembetu', 'M', '1967-11-10', '', 'OTHER', 1, 1, 1, 1, 1, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 19, NULL, '', NULL),
(102, 'Martha', 'Chiwangu', 'F', '1969-07-25', '', 'OTHER', 1, 1, 1, 1, 1, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 19, NULL, '', NULL),
(103, 'Idda', 'Tarimo', 'F', '1972-09-05', '', 'OTHER', 1, 1, 1, 1, 1, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 22, NULL, '', NULL),
(104, 'Dorothea', 'Manyesela', 'F', '1974-03-18', '', 'OTHER', 1, 1, 1, 1, 1, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 22, NULL, '', NULL),
(105, 'Edgar', 'Mbuyela', 'M', '1978-07-13', '', 'OTHER', 1, 1, 1, 1, 1, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 21, NULL, '', NULL),
(106, 'Florentina', 'Nyakibona', 'F', '1976-12-22', '', 'OTHER', 1, 1, 1, 1, 1, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 22, NULL, '', NULL),
(107, 'Rose', 'Berege', 'F', '1980-08-08', '', 'OTHER', 1, 1, 1, 1, 1, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 19, NULL, '', NULL),
(108, 'Theresia', 'Mwaya', 'F', '1982-04-02', '', 'OTHER', 1, 1, 1, 1, 1, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 21, NULL, '', NULL),
(109, 'Michelle', 'Mihayo', 'F', '1985-09-15', '', 'OTHER', 1, 1, 1, 1, 1, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 22, NULL, '', NULL),
(110, 'Happiness', 'Malali', 'F', '1987-06-30', '', 'OTHER', 1, 1, 1, 1, 1, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 17, NULL, '', NULL),
(111, 'Alex', 'Jumbo', 'M', '1983-03-12', '', 'OTHER', 1, 1, 1, 1, 1, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 20, NULL, '', 18),
(112, 'Demetrius', 'Kaigarula', 'M', '1965-05-20', '0754309859', 'OTHER', 0, 1, 0, 0, 1, 'Community Treasurer', '2026-07-03 14:33:18.000000', '2026-08-29 11:29:12.000000', 25, 61, '', NULL),
(113, 'Elizabeth', 'Nyenja', 'F', NULL, '', 'OTHER', 1, 1, 0, 0, 1, '', '2026-07-03 14:33:18.000000', '2026-08-29 07:03:20.000000', 25, NULL, '', NULL),
(114, 'Mary', 'Andrew', 'F', '1973-02-15', '', 'OTHER', 1, 1, 1, 1, 1, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 25, NULL, '', NULL),
(115, 'Vumilia', 'Charles', 'F', '1975-08-20', '', 'OTHER', 1, 1, 1, 1, 1, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 24, NULL, '', NULL),
(116, 'Juliana', 'Ndaki', 'F', '1977-12-03', '', 'OTHER', 1, 1, 1, 1, 1, '', '2026-07-03 14:33:18.000000', '2026-07-03 14:33:18.000000', 25, NULL, '', NULL),
(117, 'mrisho jumanne issa', 'mgweno', 'M', NULL, '+255657315955', 'CHILD', 1, 1, 0, 1, 0, '', '2026-08-29 06:04:31.000000', '2026-08-29 06:04:43.000000', 24, NULL, '', NULL),
(118, 'mrisho jumanne', 'mgweno', 'M', NULL, '', 'CHILD', 1, 1, 1, 0, 0, '', '2026-08-29 06:40:32.000000', '2026-08-29 06:40:32.000000', 24, NULL, '', NULL),
(119, 'mrisho jumanne issa', 'mgweno', 'M', '1996-01-01', '', 'CHILD', 1, 1, 0, 0, 0, '', '2026-08-29 07:25:13.000000', '2026-08-29 07:25:13.000000', 24, 30, '', NULL);

-- --------------------------------------------------------

--
-- Table structure for table `wanajumuiya_zone`
--

CREATE TABLE `wanajumuiya_zone` (
  `id` bigint(20) NOT NULL,
  `name` varchar(100) NOT NULL,
  `description` longtext NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `wanajumuiya_zone`
--

INSERT INTO `wanajumuiya_zone` (`id`, `name`, `description`, `created_at`, `updated_at`) VALUES
(6, 'MT. FRANCIS WA ASIZ', '', '2026-06-28 09:12:25.000000', '2026-06-28 09:12:25.000000'),
(7, 'Immaculate Zone', 'Zone covering Epifania parish center and surrounding areas', '2026-07-03 14:20:46.000000', '2026-07-03 14:20:46.000000'),
(8, 'Benedict Zone', 'Zone named after St. Benedict', '2026-07-03 14:20:46.000000', '2026-07-03 14:20:46.000000'),
(9, 'Francis of Assisi Zone', 'Zone serving the western part of the parish', '2026-07-03 14:20:46.000000', '2026-07-03 14:20:46.000000'),
(10, 'Karoli Lwanga Zone', 'Zone named after St. Charles Lwanga', '2026-07-03 14:20:46.000000', '2026-07-03 14:20:46.000000');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `auth_group`
--
ALTER TABLE `auth_group`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `name` (`name`);

--
-- Indexes for table `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  ADD KEY `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` (`permission_id`);

--
-- Indexes for table `auth_permission`
--
ALTER TABLE `auth_permission`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`);

--
-- Indexes for table `django_admin_log`
--
ALTER TABLE `django_admin_log`
  ADD PRIMARY KEY (`id`),
  ADD KEY `django_admin_log_content_type_id_c4bce8eb_fk_django_co` (`content_type_id`),
  ADD KEY `django_admin_log_user_id_c564eba6_fk_wafanyakazi_customuser_id` (`user_id`);

--
-- Indexes for table `django_content_type`
--
ALTER TABLE `django_content_type`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`);

--
-- Indexes for table `django_migrations`
--
ALTER TABLE `django_migrations`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `django_session`
--
ALTER TABLE `django_session`
  ADD PRIMARY KEY (`session_key`),
  ADD KEY `django_session_expire_date_a5c62663` (`expire_date`);

--
-- Indexes for table `fedha_baptismlevyrate`
--
ALTER TABLE `fedha_baptismlevyrate`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `fedha_baptismlevyrate_financial_year_id_commun_60a2b533_uniq` (`financial_year_id`,`community_id`),
  ADD KEY `fedha_baptismlevyrat_community_id_03d5391b_fk_wanajumui` (`community_id`);

--
-- Indexes for table `fedha_budgethead`
--
ALTER TABLE `fedha_budgethead`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `name` (`name`),
  ADD KEY `fedha_budgethead_financial_year_id_c5a6bd1d_fk_fedha_fin` (`financial_year_id`);

--
-- Indexes for table `fedha_cashbookentry`
--
ALTER TABLE `fedha_cashbookentry`
  ADD PRIMARY KEY (`id`),
  ADD KEY `fedha_cashbookentry_category_id_e0f06e41_fk_fedha_cas` (`category_id`);

--
-- Indexes for table `fedha_cashcategory`
--
ALTER TABLE `fedha_cashcategory`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `name` (`name`),
  ADD KEY `fedha_cashcategory_default_budget_head__791d8900_fk_fedha_bud` (`default_budget_head_id`);

--
-- Indexes for table `fedha_collectionbatch`
--
ALTER TABLE `fedha_collectionbatch`
  ADD PRIMARY KEY (`id`),
  ADD KEY `fedha_collectionbatc_approved_by_id_113a9fbd_fk_wafanyaka` (`approved_by_id`),
  ADD KEY `fedha_collectionbatc_community_id_ebd683a0_fk_wanajumui` (`community_id`),
  ADD KEY `fedha_collectionbatc_created_by_id_f97a3daf_fk_wafanyaka` (`created_by_id`);

--
-- Indexes for table `fedha_contribution`
--
ALTER TABLE `fedha_contribution`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `receipt_number` (`receipt_number`),
  ADD KEY `fedha_contribution_member_id_1fc3e1bc_fk_wanajumuiya_member_id` (`member_id`),
  ADD KEY `fedha_contribution_budget_head_id_c1dd74cb_fk_fedha_bud` (`budget_head_id`),
  ADD KEY `fedha_contribution_collection_batch_id_10848544_fk_fedha_col` (`collection_batch_id`);

--
-- Indexes for table `fedha_financialyear`
--
ALTER TABLE `fedha_financialyear`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `name` (`name`);

--
-- Indexes for table `fedha_householdpledge`
--
ALTER TABLE `fedha_householdpledge`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `fedha_householdpledge_household_id_financial_y_3339c986_uniq` (`household_id`,`financial_year_id`,`pledge_type`),
  ADD KEY `fedha_householdpledg_created_by_id_d8b424b5_fk_wafanyaka` (`created_by_id`),
  ADD KEY `fedha_householdpledg_financial_year_id_6684df46_fk_fedha_fin` (`financial_year_id`);

--
-- Indexes for table `fedha_receiptsequence`
--
ALTER TABLE `fedha_receiptsequence`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `fedha_receiptsequence_contribution_type_year_e76210d9_uniq` (`contribution_type`,`year`);

--
-- Indexes for table `liturujia_sacrament`
--
ALTER TABLE `liturujia_sacrament`
  ADD PRIMARY KEY (`id`),
  ADD KEY `liturujia_sacrament_member_id_012eafbb_fk_wanajumuiya_member_id` (`member_id`);

--
-- Indexes for table `mali_assetcategory`
--
ALTER TABLE `mali_assetcategory`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `name` (`name`);

--
-- Indexes for table `mali_assetitem`
--
ALTER TABLE `mali_assetitem`
  ADD PRIMARY KEY (`id`),
  ADD KEY `mali_assetitem_category_id_9f39588c_fk_mali_assetcategory_id` (`category_id`);

--
-- Indexes for table `matukio_event`
--
ALTER TABLE `matukio_event`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `wafanyakazi_adminhod`
--
ALTER TABLE `wafanyakazi_adminhod`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `user_id` (`user_id`);

--
-- Indexes for table `wafanyakazi_customuser`
--
ALTER TABLE `wafanyakazi_customuser`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`);

--
-- Indexes for table `wafanyakazi_customuser_groups`
--
ALTER TABLE `wafanyakazi_customuser_groups`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `wafanyakazi_customuser_g_customuser_id_group_id_b7527349_uniq` (`customuser_id`,`group_id`),
  ADD KEY `wafanyakazi_customuser_groups_group_id_9537d404_fk_auth_group_id` (`group_id`);

--
-- Indexes for table `wafanyakazi_customuser_user_permissions`
--
ALTER TABLE `wafanyakazi_customuser_user_permissions`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `wafanyakazi_customuser_u_customuser_id_permission_26e7a356_uniq` (`customuser_id`,`permission_id`),
  ADD KEY `wafanyakazi_customus_permission_id_0bf8d7f2_fk_auth_perm` (`permission_id`);

--
-- Indexes for table `wafanyakazi_staff`
--
ALTER TABLE `wafanyakazi_staff`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `user_id` (`user_id`);

--
-- Indexes for table `wanajumuiya_attendance`
--
ALTER TABLE `wanajumuiya_attendance`
  ADD PRIMARY KEY (`id`),
  ADD KEY `wanajumuiya_attendan_member_id_b95b95ba_fk_wanajumui` (`member_id`);

--
-- Indexes for table `wanajumuiya_community`
--
ALTER TABLE `wanajumuiya_community`
  ADD PRIMARY KEY (`id`),
  ADD KEY `wanajumuiya_community_zone_id_ffbbaafb_fk_wanajumuiya_zone_id` (`zone_id`),
  ADD KEY `wanajumuiya_communit_leader_id_22d4be6a_fk_wafanyaka` (`leader_id`);

--
-- Indexes for table `wanajumuiya_household`
--
ALTER TABLE `wanajumuiya_household`
  ADD PRIMARY KEY (`id`),
  ADD KEY `wanajumuiya_househol_community_id_f8ce77f8_fk_wanajumui` (`community_id`);

--
-- Indexes for table `wanajumuiya_member`
--
ALTER TABLE `wanajumuiya_member`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `user_id` (`user_id`),
  ADD KEY `wanajumuiya_member_household_id_3125da54_fk_wanajumui` (`household_id`);

--
-- Indexes for table `wanajumuiya_zone`
--
ALTER TABLE `wanajumuiya_zone`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `name` (`name`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `auth_group`
--
ALTER TABLE `auth_group`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `auth_permission`
--
ALTER TABLE `auth_permission`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=105;

--
-- AUTO_INCREMENT for table `django_admin_log`
--
ALTER TABLE `django_admin_log`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `django_content_type`
--
ALTER TABLE `django_content_type`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=27;

--
-- AUTO_INCREMENT for table `django_migrations`
--
ALTER TABLE `django_migrations`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=34;

--
-- AUTO_INCREMENT for table `fedha_baptismlevyrate`
--
ALTER TABLE `fedha_baptismlevyrate`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=19;

--
-- AUTO_INCREMENT for table `fedha_budgethead`
--
ALTER TABLE `fedha_budgethead`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=18;

--
-- AUTO_INCREMENT for table `fedha_cashbookentry`
--
ALTER TABLE `fedha_cashbookentry`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=27;

--
-- AUTO_INCREMENT for table `fedha_cashcategory`
--
ALTER TABLE `fedha_cashcategory`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=35;

--
-- AUTO_INCREMENT for table `fedha_collectionbatch`
--
ALTER TABLE `fedha_collectionbatch`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `fedha_contribution`
--
ALTER TABLE `fedha_contribution`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=242;

--
-- AUTO_INCREMENT for table `fedha_financialyear`
--
ALTER TABLE `fedha_financialyear`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- AUTO_INCREMENT for table `fedha_householdpledge`
--
ALTER TABLE `fedha_householdpledge`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `fedha_receiptsequence`
--
ALTER TABLE `fedha_receiptsequence`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT for table `liturujia_sacrament`
--
ALTER TABLE `liturujia_sacrament`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=391;

--
-- AUTO_INCREMENT for table `mali_assetcategory`
--
ALTER TABLE `mali_assetcategory`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=81;

--
-- AUTO_INCREMENT for table `mali_assetitem`
--
ALTER TABLE `mali_assetitem`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=807;

--
-- AUTO_INCREMENT for table `matukio_event`
--
ALTER TABLE `matukio_event`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT for table `wafanyakazi_adminhod`
--
ALTER TABLE `wafanyakazi_adminhod`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `wafanyakazi_customuser`
--
ALTER TABLE `wafanyakazi_customuser`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=30;

--
-- AUTO_INCREMENT for table `wafanyakazi_customuser_groups`
--
ALTER TABLE `wafanyakazi_customuser_groups`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `wafanyakazi_customuser_user_permissions`
--
ALTER TABLE `wafanyakazi_customuser_user_permissions`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `wafanyakazi_staff`
--
ALTER TABLE `wafanyakazi_staff`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;

--
-- AUTO_INCREMENT for table `wanajumuiya_attendance`
--
ALTER TABLE `wanajumuiya_attendance`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `wanajumuiya_community`
--
ALTER TABLE `wanajumuiya_community`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=39;

--
-- AUTO_INCREMENT for table `wanajumuiya_household`
--
ALTER TABLE `wanajumuiya_household`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=33;

--
-- AUTO_INCREMENT for table `wanajumuiya_member`
--
ALTER TABLE `wanajumuiya_member`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=120;

--
-- AUTO_INCREMENT for table `wanajumuiya_zone`
--
ALTER TABLE `wanajumuiya_zone`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  ADD CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  ADD CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`);

--
-- Constraints for table `auth_permission`
--
ALTER TABLE `auth_permission`
  ADD CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`);

--
-- Constraints for table `django_admin_log`
--
ALTER TABLE `django_admin_log`
  ADD CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`),
  ADD CONSTRAINT `django_admin_log_user_id_c564eba6_fk_wafanyakazi_customuser_id` FOREIGN KEY (`user_id`) REFERENCES `wafanyakazi_customuser` (`id`);

--
-- Constraints for table `fedha_baptismlevyrate`
--
ALTER TABLE `fedha_baptismlevyrate`
  ADD CONSTRAINT `fedha_baptismlevyrat_community_id_03d5391b_fk_wanajumui` FOREIGN KEY (`community_id`) REFERENCES `wanajumuiya_community` (`id`),
  ADD CONSTRAINT `fedha_baptismlevyrat_financial_year_id_ebaba509_fk_fedha_fin` FOREIGN KEY (`financial_year_id`) REFERENCES `fedha_financialyear` (`id`);

--
-- Constraints for table `fedha_budgethead`
--
ALTER TABLE `fedha_budgethead`
  ADD CONSTRAINT `fedha_budgethead_financial_year_id_c5a6bd1d_fk_fedha_fin` FOREIGN KEY (`financial_year_id`) REFERENCES `fedha_financialyear` (`id`);

--
-- Constraints for table `fedha_cashbookentry`
--
ALTER TABLE `fedha_cashbookentry`
  ADD CONSTRAINT `fedha_cashbookentry_category_id_e0f06e41_fk_fedha_cas` FOREIGN KEY (`category_id`) REFERENCES `fedha_cashcategory` (`id`);

--
-- Constraints for table `fedha_cashcategory`
--
ALTER TABLE `fedha_cashcategory`
  ADD CONSTRAINT `fedha_cashcategory_default_budget_head__791d8900_fk_fedha_bud` FOREIGN KEY (`default_budget_head_id`) REFERENCES `fedha_budgethead` (`id`);

--
-- Constraints for table `fedha_collectionbatch`
--
ALTER TABLE `fedha_collectionbatch`
  ADD CONSTRAINT `fedha_collectionbatc_approved_by_id_113a9fbd_fk_wafanyaka` FOREIGN KEY (`approved_by_id`) REFERENCES `wafanyakazi_customuser` (`id`),
  ADD CONSTRAINT `fedha_collectionbatc_community_id_ebd683a0_fk_wanajumui` FOREIGN KEY (`community_id`) REFERENCES `wanajumuiya_community` (`id`),
  ADD CONSTRAINT `fedha_collectionbatc_created_by_id_f97a3daf_fk_wafanyaka` FOREIGN KEY (`created_by_id`) REFERENCES `wafanyakazi_customuser` (`id`);

--
-- Constraints for table `fedha_contribution`
--
ALTER TABLE `fedha_contribution`
  ADD CONSTRAINT `fedha_contribution_budget_head_id_c1dd74cb_fk_fedha_bud` FOREIGN KEY (`budget_head_id`) REFERENCES `fedha_budgethead` (`id`),
  ADD CONSTRAINT `fedha_contribution_collection_batch_id_10848544_fk_fedha_col` FOREIGN KEY (`collection_batch_id`) REFERENCES `fedha_collectionbatch` (`id`),
  ADD CONSTRAINT `fedha_contribution_member_id_1fc3e1bc_fk_wanajumuiya_member_id` FOREIGN KEY (`member_id`) REFERENCES `wanajumuiya_member` (`id`);

--
-- Constraints for table `fedha_householdpledge`
--
ALTER TABLE `fedha_householdpledge`
  ADD CONSTRAINT `fedha_householdpledg_created_by_id_d8b424b5_fk_wafanyaka` FOREIGN KEY (`created_by_id`) REFERENCES `wafanyakazi_customuser` (`id`),
  ADD CONSTRAINT `fedha_householdpledg_financial_year_id_6684df46_fk_fedha_fin` FOREIGN KEY (`financial_year_id`) REFERENCES `fedha_financialyear` (`id`),
  ADD CONSTRAINT `fedha_householdpledg_household_id_fd07c67b_fk_wanajumui` FOREIGN KEY (`household_id`) REFERENCES `wanajumuiya_household` (`id`);

--
-- Constraints for table `liturujia_sacrament`
--
ALTER TABLE `liturujia_sacrament`
  ADD CONSTRAINT `liturujia_sacrament_member_id_012eafbb_fk_wanajumuiya_member_id` FOREIGN KEY (`member_id`) REFERENCES `wanajumuiya_member` (`id`);

--
-- Constraints for table `mali_assetitem`
--
ALTER TABLE `mali_assetitem`
  ADD CONSTRAINT `mali_assetitem_category_id_9f39588c_fk_mali_assetcategory_id` FOREIGN KEY (`category_id`) REFERENCES `mali_assetcategory` (`id`);

--
-- Constraints for table `wafanyakazi_adminhod`
--
ALTER TABLE `wafanyakazi_adminhod`
  ADD CONSTRAINT `wafanyakazi_adminhod_user_id_ffee6da6_fk_wafanyaka` FOREIGN KEY (`user_id`) REFERENCES `wafanyakazi_customuser` (`id`);

--
-- Constraints for table `wafanyakazi_customuser_groups`
--
ALTER TABLE `wafanyakazi_customuser_groups`
  ADD CONSTRAINT `wafanyakazi_customus_customuser_id_81005a45_fk_wafanyaka` FOREIGN KEY (`customuser_id`) REFERENCES `wafanyakazi_customuser` (`id`),
  ADD CONSTRAINT `wafanyakazi_customuser_groups_group_id_9537d404_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`);

--
-- Constraints for table `wafanyakazi_customuser_user_permissions`
--
ALTER TABLE `wafanyakazi_customuser_user_permissions`
  ADD CONSTRAINT `wafanyakazi_customus_customuser_id_6920bb16_fk_wafanyaka` FOREIGN KEY (`customuser_id`) REFERENCES `wafanyakazi_customuser` (`id`),
  ADD CONSTRAINT `wafanyakazi_customus_permission_id_0bf8d7f2_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`);

--
-- Constraints for table `wafanyakazi_staff`
--
ALTER TABLE `wafanyakazi_staff`
  ADD CONSTRAINT `wafanyakazi_staff_user_id_de33fd89_fk_wafanyakazi_customuser_id` FOREIGN KEY (`user_id`) REFERENCES `wafanyakazi_customuser` (`id`);

--
-- Constraints for table `wanajumuiya_attendance`
--
ALTER TABLE `wanajumuiya_attendance`
  ADD CONSTRAINT `wanajumuiya_attendan_member_id_b95b95ba_fk_wanajumui` FOREIGN KEY (`member_id`) REFERENCES `wanajumuiya_member` (`id`);

--
-- Constraints for table `wanajumuiya_community`
--
ALTER TABLE `wanajumuiya_community`
  ADD CONSTRAINT `wanajumuiya_communit_leader_id_22d4be6a_fk_wafanyaka` FOREIGN KEY (`leader_id`) REFERENCES `wafanyakazi_customuser` (`id`),
  ADD CONSTRAINT `wanajumuiya_community_zone_id_ffbbaafb_fk_wanajumuiya_zone_id` FOREIGN KEY (`zone_id`) REFERENCES `wanajumuiya_zone` (`id`);

--
-- Constraints for table `wanajumuiya_household`
--
ALTER TABLE `wanajumuiya_household`
  ADD CONSTRAINT `wanajumuiya_househol_community_id_f8ce77f8_fk_wanajumui` FOREIGN KEY (`community_id`) REFERENCES `wanajumuiya_community` (`id`);

--
-- Constraints for table `wanajumuiya_member`
--
ALTER TABLE `wanajumuiya_member`
  ADD CONSTRAINT `wanajumuiya_member_household_id_3125da54_fk_wanajumui` FOREIGN KEY (`household_id`) REFERENCES `wanajumuiya_household` (`id`),
  ADD CONSTRAINT `wanajumuiya_member_user_id_0410669d_fk_wafanyakazi_customuser_id` FOREIGN KEY (`user_id`) REFERENCES `wafanyakazi_customuser` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
