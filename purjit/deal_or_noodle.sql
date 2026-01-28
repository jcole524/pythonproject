-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Jan 28, 2026 at 03:21 PM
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
-- Database: `deal_or_noodle`
--

-- --------------------------------------------------------

--
-- Table structure for table `categories`
--

CREATE TABLE `categories` (
  `id` int(11) NOT NULL,
  `name` varchar(50) NOT NULL,
  `description` text DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `categories`
--

INSERT INTO `categories` (`id`, `name`, `description`, `created_at`) VALUES
(1, 'Noodles', 'Delicious noodle dishes', '2025-12-10 08:44:41'),
(2, 'Rice Meals', 'Hearty rice-based meals', '2025-12-10 08:44:41'),
(3, 'Appetizers', 'Start your meal right', '2025-12-10 08:44:41'),
(4, 'Beverages', 'Refreshing drinks', '2025-12-10 08:44:41'),
(5, 'Desserts', 'Sweet endings', '2025-12-10 08:44:41');

-- --------------------------------------------------------

--
-- Table structure for table `menu_items`
--

CREATE TABLE `menu_items` (
  `id` int(11) NOT NULL,
  `category_id` int(11) NOT NULL,
  `name` varchar(100) NOT NULL,
  `description` text DEFAULT NULL,
  `price` decimal(10,2) NOT NULL,
  `image_path` varchar(255) DEFAULT NULL,
  `is_available` tinyint(1) DEFAULT 1,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `menu_items`
--

INSERT INTO `menu_items` (`id`, `category_id`, `name`, `description`, `price`, `image_path`, `is_available`, `created_at`) VALUES
(214, 2, 'Chicken Adobo Rice', 'Classic Filipino adobo chicken served with steamed rice', 95.00, 'assets/menu_images/2_rice/chicken_adobo.jpg', 1, '2025-12-16 00:56:48'),
(215, 2, 'Pork Sisig Rice', 'Sizzling pork sisig served over garlic rice with egg', 110.00, 'assets/menu_images/2_rice/pork_sisig.jpg', 1, '2025-12-16 00:56:48'),
(216, 2, 'Beef Tapa Meal', 'Marinated beef tapa with garlic rice and fried egg', 120.00, 'assets/menu_images/2_rice/beef_tapa.jpg', 1, '2025-12-16 00:56:48'),
(217, 2, 'Lechon Kawali Rice', 'Crispy deep-fried pork belly with rice and liver sauce', 115.00, 'assets/menu_images/2_rice/lechon_kawali.jpg', 1, '2025-12-16 00:56:48'),
(218, 2, 'Chicken Teriyaki Bowl', 'Grilled chicken with teriyaki glaze over Japanese rice', 105.00, 'assets/menu_images/2_rice/chicken_teriyaki.jpg', 1, '2025-12-16 00:56:48'),
(219, 3, 'Crispy Lumpia Shanghai', 'Filipino spring rolls filled with pork and vegetables (6 pcs)', 75.00, 'assets/menu_images/3_appetizers/lumpia_shanghai.jpg', 1, '2025-12-16 00:56:48'),
(220, 3, 'Chicken Wings Platter', 'Golden fried chicken wings with choice of sauce (8 pcs)', 140.00, 'assets/menu_images/3_appetizers/chicken_wings.jpg', 1, '2025-12-16 00:56:48'),
(221, 3, 'Dynamite Lumpia', 'Spicy cheese-stuffed chili peppers wrapped in spring roll (5 pcs)', 85.00, 'assets/menu_images/3_appetizers/dynamite_lumpia.jpg', 1, '2025-12-16 00:56:48'),
(222, 3, 'Calamares', 'Crispy fried squid rings with vinegar dip', 120.00, 'assets/menu_images/3_appetizers/calamares.jpg', 1, '2025-12-16 00:56:48'),
(223, 3, 'Cheese Sticks', 'Crispy cheese-filled spring rolls (8 pcs)', 70.00, 'assets/menu_images/3_appetizers/cheese_sticks.jpg', 1, '2025-12-16 00:56:48'),
(224, 4, 'Mango Shake', 'Fresh mango blended with milk and ice', 65.00, 'assets/menu_images/4_drinks/mango_shake.jpg', 1, '2025-12-16 00:56:48'),
(225, 4, 'Iced Coffee', 'Refreshing iced coffee with milk and sugar', 55.00, 'assets/menu_images/4_drinks/iced_coffee.jpg', 1, '2025-12-16 00:56:48'),
(226, 4, 'Calamansi Juice', 'Filipino lime juice, freshly squeezed', 45.00, 'assets/menu_images/4_drinks/calamansi_juice.jpg', 1, '2025-12-16 00:56:48'),
(227, 4, 'Strawberry Smoothie', 'Creamy strawberry smoothie with yogurt', 70.00, 'assets/menu_images/4_drinks/strawberry_smoothie.jpg', 1, '2025-12-16 00:56:48'),
(228, 4, 'Buko Juice', 'Fresh young coconut juice', 50.00, 'assets/menu_images/4_drinks/buko_juice.jpg', 1, '2025-12-16 00:56:48'),
(229, 5, 'Halo-Halo', 'Classic Filipino shaved ice dessert with mixed ingredients', 85.00, 'assets/menu_images/5_desserts/halo_halo.jpg', 1, '2025-12-16 00:56:48'),
(230, 5, 'Leche Flan', 'Creamy caramel custard dessert', 60.00, 'assets/menu_images/5_desserts/leche_flan.jpg', 1, '2025-12-16 00:56:48'),
(231, 5, 'Ube Halaya', 'Purple yam jam served with latik topping', 55.00, 'assets/menu_images/5_desserts/ube_halaya.jpg', 1, '2025-12-16 00:56:48'),
(232, 5, 'Buko Pandan', 'Young coconut and pandan jelly in sweet cream', 65.00, 'assets/menu_images/5_desserts/buko_pandan.jpg', 1, '2025-12-16 00:56:48'),
(233, 5, 'Turon', 'Banana spring rolls with jackfruit and caramel (3 pcs)', 50.00, 'assets/menu_images/5_desserts/turon.jpg', 1, '2025-12-16 00:56:48'),
(234, 1, 'Classic Pancit Canton', 'Stir-fried egg noodles with vegetables, chicken, and savory sauce', 85.00, 'assets/menu_images/1_noodles/pancit_canton.jpg', 1, '2025-12-16 01:03:08'),
(235, 1, 'Spicy Ramen', 'Japanese-style ramen with spicy broth, pork belly, and soft-boiled egg', 120.00, 'assets/menu_images/1_noodles/spicy_ramen.jpg', 1, '2025-12-16 01:03:08'),
(236, 1, 'Beef Mami', 'Traditional beef noodle soup with tender beef slices and flavorful broth', 95.00, 'assets/menu_images/1_noodles/beef_mami.jpg', 1, '2025-12-16 01:03:08'),
(237, 1, 'Seafood Palabok', 'Rice noodles topped with shrimp sauce, hard-boiled eggs, and crispy toppings', 110.00, 'assets/menu_images/1_noodles/seafood_palabok.jpg', 1, '2025-12-16 01:03:08'),
(238, 1, 'Chicken Sotanghon', 'Glass noodles with chicken, vegetables in clear savory soup', 90.00, 'assets/menu_images/1_noodles/chicken_sotanghon.jpg', 1, '2025-12-16 01:03:08'),
(244, 1, 'Pancit Bihon Guisado', 'Thin rice noodles stir-fried with vegetables and chicken.', 90.00, 'assets/menu_images/1_noodles/pancit_bihon.jpg', 1, '2025-12-16 10:27:55'),
(245, 2, 'Sisig Rice Bowl', 'Sizzling pork sisig served on top of steamed garlic rice.', 110.00, 'assets/menu_images/2_rice/sisig_rice_bowl.jpg', 1, '2025-12-16 10:27:55'),
(246, 3, 'Cheese Quesadilla', 'Grilled tortilla filled with melted cheese and herbs.', 80.00, 'assets/menu_images/3_appetizers/cheese_quesadilla.jpg', 1, '2025-12-16 10:27:55'),
(247, 4, 'Calamansi Iced Tea', 'Refreshing iced tea infused with fresh calamansi juice.', 60.00, 'assets/menu_images/4_drinks/calamansi_iced_tea.jpg', 1, '2025-12-16 10:27:55'),
(248, 5, 'Mango Bravo', 'Layered dessert with meringue, cream, and fresh mangoes.', 95.00, 'assets/menu_images/5_desserts/mango_bravo.jpg', 1, '2025-12-16 10:27:56');

-- --------------------------------------------------------

--
-- Table structure for table `orders`
--

CREATE TABLE `orders` (
  `id` int(11) NOT NULL,
  `order_number` int(11) NOT NULL,
  `user_id` int(11) DEFAULT NULL,
  `total_amount` decimal(10,2) NOT NULL,
  `order_date` datetime NOT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `orders`
--

INSERT INTO `orders` (`id`, `order_number`, `user_id`, `total_amount`, `order_date`, `created_at`) VALUES
(1, 1000, NULL, 110.00, '2025-12-16 10:00:37', '2025-12-16 02:00:37'),
(2, 1001, NULL, 110.00, '2025-12-16 10:00:40', '2025-12-16 02:00:40'),
(3, 1002, NULL, 110.00, '2025-12-16 10:00:59', '2025-12-16 02:00:59'),
(4, 1003, NULL, 1040.00, '2025-12-16 10:10:15', '2025-12-16 02:10:15'),
(5, 1004, NULL, 90.00, '2025-12-16 10:10:33', '2025-12-16 02:10:33'),
(6, 1005, NULL, 120.00, '2025-12-16 10:24:52', '2025-12-16 02:24:52'),
(7, 1006, NULL, 415.00, '2025-12-16 11:26:48', '2025-12-16 03:26:48'),
(8, 1007, NULL, 1105.00, '2025-12-16 18:20:17', '2025-12-16 10:20:17'),
(9, 1008, NULL, 180.00, '2025-12-16 18:20:23', '2025-12-16 10:20:23'),
(10, 1009, NULL, 95.00, '2025-12-16 20:23:32', '2025-12-16 12:23:32'),
(11, 1010, NULL, 55.00, '2025-12-16 21:07:09', '2025-12-16 13:07:09'),
(12, 1011, NULL, 65.00, '2025-12-16 21:07:45', '2025-12-16 13:07:45'),
(13, 1012, NULL, 110.00, '2025-12-16 22:18:20', '2025-12-16 14:18:20'),
(14, 1013, NULL, 110.00, '2025-12-16 22:18:23', '2025-12-16 14:18:23'),
(15, 1014, NULL, 1555.00, '2025-12-16 22:18:35', '2025-12-16 14:18:35'),
(16, 1015, NULL, 110.00, '2025-12-17 00:31:58', '2025-12-16 16:31:58'),
(17, 1016, NULL, 2950.00, '2025-12-17 01:37:32', '2025-12-16 17:37:32'),
(18, 1017, NULL, 185.00, '2025-12-17 13:05:35', '2025-12-17 05:05:35'),
(19, 1018, NULL, 90.00, '2025-12-17 13:06:12', '2025-12-17 05:06:12'),
(20, 1019, NULL, 20245.00, '2025-12-17 13:25:03', '2025-12-17 05:25:03'),
(21, 0, NULL, 120.00, '2025-12-17 18:07:47', '2025-12-17 10:07:47'),
(30, 1020, NULL, 85.00, '2025-12-17 18:52:18', '2025-12-17 10:52:18'),
(31, 1021, NULL, 95.00, '2025-12-17 18:52:55', '2025-12-17 10:52:55'),
(32, 1022, NULL, 90.00, '2025-12-17 18:53:20', '2025-12-17 10:53:20'),
(33, 1023, NULL, 90.00, '2025-12-17 18:53:43', '2025-12-17 10:53:43'),
(34, 1024, NULL, 110.00, '2025-12-17 18:54:05', '2025-12-17 10:54:05'),
(35, 1025, NULL, 110.00, '2025-12-17 18:54:18', '2025-12-17 10:54:18'),
(36, 1026, NULL, 110.00, '2025-12-17 19:19:12', '2025-12-17 11:19:12'),
(37, 1027, NULL, 220.00, '2025-12-17 19:19:16', '2025-12-17 11:19:16'),
(38, 1028, NULL, 95.00, '2025-12-17 19:39:24', '2025-12-17 11:39:24'),
(39, 1029, NULL, 95.00, '2025-12-17 19:51:25', '2025-12-17 11:51:25'),
(40, 1030, NULL, 450.00, '2025-12-18 01:28:25', '2025-12-17 17:28:25'),
(41, 1031, NULL, 1125.00, '2025-12-18 01:33:33', '2025-12-17 17:33:33'),
(42, 1032, NULL, 1170.00, '2025-12-18 01:34:12', '2025-12-17 17:34:12'),
(43, 1033, NULL, 845.00, '2025-12-18 01:34:30', '2025-12-17 17:34:30'),
(44, 1034, NULL, 425.00, '2025-12-18 15:18:55', '2025-12-18 07:18:55'),
(45, 1035, NULL, 1020.00, '2025-12-18 15:51:32', '2025-12-18 07:51:32'),
(46, 1036, NULL, 16305.00, '2025-12-18 17:03:22', '2025-12-18 09:03:22'),
(47, 1037, NULL, 65.00, '2025-12-18 18:04:22', '2025-12-18 10:04:22'),
(48, 1038, NULL, 110.00, '2025-12-18 23:58:43', '2025-12-18 15:58:43'),
(49, 1039, NULL, 95.00, '2025-12-18 23:58:45', '2025-12-18 15:58:45'),
(50, 1040, NULL, 90.00, '2025-12-18 23:58:48', '2025-12-18 15:58:48'),
(51, 1041, NULL, 120.00, '2025-12-18 23:58:51', '2025-12-18 15:58:51'),
(52, 1042, NULL, 85.00, '2025-12-18 23:58:54', '2025-12-18 15:58:54'),
(53, 1043, NULL, 90.00, '2025-12-18 23:58:57', '2025-12-18 15:58:57'),
(54, 1044, NULL, 120.00, '2025-12-18 23:59:00', '2025-12-18 15:59:00'),
(55, 1045, NULL, 120.00, '2025-12-18 23:59:04', '2025-12-18 15:59:04'),
(56, 1046, NULL, 105.00, '2025-12-18 23:59:06', '2025-12-18 15:59:06'),
(57, 1047, NULL, 70.00, '2025-12-18 23:59:11', '2025-12-18 15:59:11'),
(58, 1048, NULL, 55.00, '2025-12-18 23:59:14', '2025-12-18 15:59:14'),
(59, 1049, NULL, 85.00, '2025-12-18 23:59:24', '2025-12-18 15:59:24'),
(60, 1050, NULL, 65.00, '2025-12-18 23:59:26', '2025-12-18 15:59:26'),
(61, 1051, NULL, 50.00, '2025-12-18 23:59:29', '2025-12-18 15:59:29'),
(62, 1052, NULL, 55.00, '2025-12-18 23:59:32', '2025-12-18 15:59:32'),
(63, 1053, NULL, 95.00, '2025-12-18 23:59:35', '2025-12-18 15:59:35'),
(64, 1054, NULL, 60.00, '2025-12-18 23:59:37', '2025-12-18 15:59:37'),
(65, 1055, NULL, 50.00, '2025-12-18 23:59:40', '2025-12-18 15:59:40'),
(66, 1056, NULL, 320.00, '2025-12-19 00:08:59', '2025-12-18 16:08:59'),
(67, 1057, NULL, 90.00, '2025-12-19 01:41:57', '2025-12-18 17:41:57'),
(68, 1058, NULL, 1260.00, '2025-12-19 03:21:48', '2025-12-18 19:21:48'),
(69, 1059, NULL, 2570.00, '2025-12-19 03:23:04', '2025-12-18 19:23:04'),
(70, 1060, NULL, 110.00, '2025-12-19 03:35:01', '2025-12-18 19:35:01'),
(71, 1061, NULL, 1525.00, '2025-12-19 15:17:13', '2025-12-19 07:17:13'),
(72, 1062, NULL, 70.00, '2025-12-19 15:17:23', '2025-12-19 07:17:23'),
(73, 1063, NULL, 85.00, '2025-12-19 15:19:28', '2025-12-19 07:19:28'),
(74, 1064, NULL, 75.00, '2025-12-19 15:21:39', '2025-12-19 07:21:39'),
(75, 1065, NULL, 450.00, '2026-01-24 04:45:13', '2026-01-23 20:45:13'),
(76, 1066, NULL, 315.00, '2026-01-24 04:45:23', '2026-01-23 20:45:23'),
(77, 1067, NULL, 545.00, '2026-01-24 05:16:31', '2026-01-23 21:16:31');

-- --------------------------------------------------------

--
-- Table structure for table `order_items`
--

CREATE TABLE `order_items` (
  `id` int(11) NOT NULL,
  `order_id` int(11) NOT NULL,
  `menu_item_id` int(11) NOT NULL,
  `quantity` int(11) NOT NULL,
  `price` decimal(10,2) NOT NULL,
  `subtotal` decimal(10,2) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `order_items`
--

INSERT INTO `order_items` (`id`, `order_id`, `menu_item_id`, `quantity`, `price`, `subtotal`) VALUES
(1, 1, 237, 1, 110.00, 110.00),
(2, 2, 237, 1, 110.00, 110.00),
(3, 3, 237, 1, 110.00, 110.00),
(4, 4, 238, 3, 90.00, 270.00),
(5, 4, 235, 1, 120.00, 120.00),
(6, 4, 236, 1, 95.00, 95.00),
(7, 4, 232, 1, 65.00, 65.00),
(8, 4, 231, 1, 55.00, 55.00),
(9, 4, 230, 3, 60.00, 180.00),
(10, 4, 229, 3, 85.00, 255.00),
(11, 5, 238, 1, 90.00, 90.00),
(12, 6, 235, 1, 120.00, 120.00),
(13, 7, 236, 1, 95.00, 95.00),
(14, 7, 237, 1, 110.00, 110.00),
(15, 7, 238, 1, 90.00, 90.00),
(16, 7, 235, 1, 120.00, 120.00),
(17, 8, 232, 17, 65.00, 1105.00),
(18, 9, 232, 1, 65.00, 65.00),
(19, 9, 231, 1, 55.00, 55.00),
(20, 9, 230, 1, 60.00, 60.00),
(21, 10, 236, 1, 95.00, 95.00),
(22, 11, 231, 1, 55.00, 55.00),
(23, 12, 232, 1, 65.00, 65.00),
(24, 13, 237, 1, 110.00, 110.00),
(25, 14, 237, 1, 110.00, 110.00),
(26, 15, 238, 15, 90.00, 1350.00),
(27, 15, 235, 1, 120.00, 120.00),
(28, 15, 234, 1, 85.00, 85.00),
(29, 16, 237, 1, 110.00, 110.00),
(30, 17, 236, 4, 95.00, 380.00),
(31, 17, 237, 4, 110.00, 440.00),
(32, 17, 234, 5, 85.00, 425.00),
(33, 17, 244, 5, 90.00, 450.00),
(34, 17, 216, 5, 120.00, 600.00),
(35, 17, 215, 5, 110.00, 550.00),
(36, 17, 218, 1, 105.00, 105.00),
(37, 18, 236, 1, 95.00, 95.00),
(38, 18, 238, 1, 90.00, 90.00),
(39, 19, 238, 1, 90.00, 90.00),
(40, 20, 235, 99, 120.00, 11880.00),
(41, 20, 238, 86, 90.00, 7740.00),
(42, 20, 214, 5, 95.00, 475.00),
(43, 20, 233, 3, 50.00, 150.00),
(44, 21, 216, 1, 120.00, 120.00),
(45, 30, 234, 1, 85.00, 85.00),
(46, 31, 236, 1, 95.00, 95.00),
(47, 32, 238, 1, 90.00, 90.00),
(48, 33, 238, 1, 90.00, 90.00),
(49, 34, 237, 1, 110.00, 110.00),
(50, 35, 237, 1, 110.00, 110.00),
(51, 36, 237, 1, 110.00, 110.00),
(52, 37, 237, 2, 110.00, 220.00),
(53, 38, 236, 1, 95.00, 95.00),
(54, 39, 236, 1, 95.00, 95.00),
(55, 40, 244, 5, 90.00, 450.00),
(56, 41, 236, 1, 95.00, 95.00),
(57, 41, 237, 1, 110.00, 110.00),
(58, 41, 235, 1, 120.00, 120.00),
(59, 41, 234, 1, 85.00, 85.00),
(60, 41, 238, 1, 90.00, 90.00),
(61, 41, 244, 1, 90.00, 90.00),
(62, 41, 215, 1, 110.00, 110.00),
(63, 41, 216, 1, 120.00, 120.00),
(64, 41, 217, 1, 115.00, 115.00),
(65, 41, 218, 1, 105.00, 105.00),
(66, 41, 221, 1, 85.00, 85.00),
(67, 42, 237, 1, 110.00, 110.00),
(68, 42, 236, 1, 95.00, 95.00),
(69, 42, 235, 1, 120.00, 120.00),
(70, 42, 234, 1, 85.00, 85.00),
(71, 42, 238, 1, 90.00, 90.00),
(72, 42, 244, 2, 90.00, 180.00),
(73, 42, 222, 1, 120.00, 120.00),
(74, 42, 221, 1, 85.00, 85.00),
(75, 42, 220, 1, 140.00, 140.00),
(76, 42, 219, 1, 75.00, 75.00),
(77, 42, 223, 1, 70.00, 70.00),
(78, 43, 236, 1, 95.00, 95.00),
(79, 43, 237, 1, 110.00, 110.00),
(80, 43, 238, 1, 90.00, 90.00),
(81, 43, 235, 1, 120.00, 120.00),
(82, 43, 234, 1, 85.00, 85.00),
(83, 43, 244, 2, 90.00, 180.00),
(84, 43, 233, 1, 50.00, 50.00),
(85, 43, 231, 1, 55.00, 55.00),
(86, 43, 230, 1, 60.00, 60.00),
(87, 44, 234, 5, 85.00, 425.00),
(88, 45, 234, 12, 85.00, 1020.00),
(89, 46, 216, 41, 120.00, 4920.00),
(90, 46, 217, 99, 115.00, 11385.00),
(91, 47, 232, 1, 65.00, 65.00),
(92, 48, 237, 1, 110.00, 110.00),
(93, 49, 236, 1, 95.00, 95.00),
(94, 50, 238, 1, 90.00, 90.00),
(95, 51, 235, 1, 120.00, 120.00),
(96, 52, 234, 1, 85.00, 85.00),
(97, 53, 244, 1, 90.00, 90.00),
(98, 54, 235, 1, 120.00, 120.00),
(99, 55, 216, 1, 120.00, 120.00),
(100, 56, 218, 1, 105.00, 105.00),
(101, 57, 227, 1, 70.00, 70.00),
(102, 58, 225, 1, 55.00, 55.00),
(103, 59, 229, 1, 85.00, 85.00),
(104, 60, 232, 1, 65.00, 65.00),
(105, 61, 233, 1, 50.00, 50.00),
(106, 62, 231, 1, 55.00, 55.00),
(107, 63, 248, 1, 95.00, 95.00),
(108, 64, 230, 1, 60.00, 60.00),
(109, 65, 233, 1, 50.00, 50.00),
(110, 66, 235, 1, 120.00, 120.00),
(111, 66, 237, 1, 110.00, 110.00),
(112, 66, 238, 1, 90.00, 90.00),
(113, 67, 238, 1, 90.00, 90.00),
(114, 68, 236, 1, 95.00, 95.00),
(115, 68, 235, 1, 120.00, 120.00),
(116, 68, 234, 1, 85.00, 85.00),
(117, 68, 237, 1, 110.00, 110.00),
(118, 68, 238, 1, 90.00, 90.00),
(119, 68, 244, 1, 90.00, 90.00),
(120, 68, 230, 1, 60.00, 60.00),
(121, 68, 232, 2, 65.00, 130.00),
(122, 68, 231, 1, 55.00, 55.00),
(123, 68, 229, 1, 85.00, 85.00),
(124, 68, 216, 1, 120.00, 120.00),
(125, 68, 217, 1, 115.00, 115.00),
(126, 68, 218, 1, 105.00, 105.00),
(127, 69, 234, 1, 85.00, 85.00),
(128, 69, 235, 1, 120.00, 120.00),
(129, 69, 236, 1, 95.00, 95.00),
(130, 69, 237, 1, 110.00, 110.00),
(131, 69, 238, 1, 90.00, 90.00),
(132, 69, 244, 1, 90.00, 90.00),
(133, 69, 214, 1, 95.00, 95.00),
(134, 69, 215, 1, 110.00, 110.00),
(135, 69, 216, 1, 120.00, 120.00),
(136, 69, 217, 1, 115.00, 115.00),
(137, 69, 218, 1, 105.00, 105.00),
(138, 69, 245, 1, 110.00, 110.00),
(139, 69, 219, 1, 75.00, 75.00),
(140, 69, 220, 1, 140.00, 140.00),
(141, 69, 221, 1, 85.00, 85.00),
(142, 69, 222, 1, 120.00, 120.00),
(143, 69, 223, 1, 70.00, 70.00),
(144, 69, 246, 1, 80.00, 80.00),
(145, 69, 224, 1, 65.00, 65.00),
(146, 69, 225, 1, 55.00, 55.00),
(147, 69, 226, 1, 45.00, 45.00),
(148, 69, 227, 1, 70.00, 70.00),
(149, 69, 228, 1, 50.00, 50.00),
(150, 69, 247, 1, 60.00, 60.00),
(151, 69, 248, 1, 95.00, 95.00),
(152, 69, 233, 1, 50.00, 50.00),
(153, 69, 232, 1, 65.00, 65.00),
(154, 69, 231, 1, 55.00, 55.00),
(155, 69, 230, 1, 60.00, 60.00),
(156, 69, 229, 1, 85.00, 85.00),
(157, 70, 237, 1, 110.00, 110.00),
(158, 71, 234, 17, 85.00, 1445.00),
(159, 71, 246, 1, 80.00, 80.00),
(160, 72, 223, 1, 70.00, 70.00),
(161, 73, 234, 1, 85.00, 85.00),
(162, 74, 219, 1, 75.00, 75.00),
(163, 75, 226, 10, 45.00, 450.00),
(164, 76, 232, 1, 65.00, 65.00),
(165, 76, 231, 1, 55.00, 55.00),
(166, 76, 230, 1, 60.00, 60.00),
(167, 76, 233, 1, 50.00, 50.00),
(168, 76, 229, 1, 85.00, 85.00),
(169, 77, 235, 1, 120.00, 120.00),
(170, 77, 236, 1, 95.00, 95.00),
(171, 77, 237, 3, 110.00, 330.00);

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `id` int(11) NOT NULL,
  `username` varchar(50) NOT NULL,
  `password_hash` varchar(64) NOT NULL,
  `email` varchar(100) DEFAULT NULL,
  `full_name` varchar(100) DEFAULT NULL,
  `is_active` tinyint(1) DEFAULT 1,
  `last_login` timestamp NULL DEFAULT NULL,
  `is_admin` tinyint(1) DEFAULT 0
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`id`, `username`, `password_hash`, `email`, `full_name`, `is_active`, `last_login`, `is_admin`) VALUES
(5, 'admin', '240be518fabd2724ddb6f04eeb1da5967448d7e831c08c8fa822809f74c720a9', 'admin@dealornoodle.com', 'Administrator', 1, '2026-01-23 21:14:36', 1),
(6, 'jjean', 'ef92b778bafe771e89245b89ecbc08a44a4e166c06659911881f383d4473e94f', 'jjean@example.com', 'Jean Johnson', 1, '2026-01-23 21:16:23', 0),
(7, 'demo', 'd3ad9315b7be5dd53b31a273b3b3aba5defe700808305aa16a3062b76658a791', 'demo@example.com', 'Demo User', 1, '2026-01-24 14:33:45', 0);

--
-- Indexes for dumped tables
--

--
-- Indexes for table `categories`
--
ALTER TABLE `categories`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `menu_items`
--
ALTER TABLE `menu_items`
  ADD PRIMARY KEY (`id`),
  ADD KEY `idx_category_id` (`category_id`);

--
-- Indexes for table `orders`
--
ALTER TABLE `orders`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `order_number` (`order_number`),
  ADD KEY `fk_orders_user_id` (`user_id`);

--
-- Indexes for table `order_items`
--
ALTER TABLE `order_items`
  ADD PRIMARY KEY (`id`),
  ADD KEY `order_id` (`order_id`),
  ADD KEY `menu_item_id` (`menu_item_id`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`),
  ADD KEY `idx_username` (`username`),
  ADD KEY `idx_email` (`email`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `categories`
--
ALTER TABLE `categories`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `menu_items`
--
ALTER TABLE `menu_items`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=249;

--
-- AUTO_INCREMENT for table `orders`
--
ALTER TABLE `orders`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=78;

--
-- AUTO_INCREMENT for table `order_items`
--
ALTER TABLE `order_items`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=172;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `menu_items`
--
ALTER TABLE `menu_items`
  ADD CONSTRAINT `menu_items_ibfk_1` FOREIGN KEY (`category_id`) REFERENCES `categories` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `orders`
--
ALTER TABLE `orders`
  ADD CONSTRAINT `fk_orders_user` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE,
  ADD CONSTRAINT `fk_orders_user_id` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `order_items`
--
ALTER TABLE `order_items`
  ADD CONSTRAINT `order_items_ibfk_1` FOREIGN KEY (`order_id`) REFERENCES `orders` (`id`) ON DELETE CASCADE,
  ADD CONSTRAINT `order_items_ibfk_2` FOREIGN KEY (`menu_item_id`) REFERENCES `menu_items` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
