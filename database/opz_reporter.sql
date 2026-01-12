-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Jan 12, 2026 at 07:48 AM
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
-- Database: `opz_reporter`
--

-- --------------------------------------------------------

--
-- Table structure for table `accountability`
--

CREATE TABLE `accountability` (
  `id` int(11) NOT NULL,
  `org_id` int(11) DEFAULT NULL,
  `percent` decimal(5,2) DEFAULT NULL,
  `level` varchar(50) DEFAULT NULL,
  `date` date DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `accountability`
--

INSERT INTO `accountability` (`id`, `org_id`, `percent`, `level`, `date`) VALUES
(1, 1, 96.00, 'Sangat Akuntabel', '2024-01-10'),
(2, 2, 94.00, 'Sangat Akuntabel', '2024-01-10'),
(3, 3, 93.00, 'Sangat Akuntabel', '2024-01-10'),
(4, 4, 90.00, 'Akuntabel', '2024-01-10'),
(5, 5, 89.00, 'Akuntabel', '2024-01-10'),
(6, 6, 97.00, 'Sangat Akuntabel', '2024-01-15'),
(7, 7, 95.00, 'Sangat Akuntabel', '2024-01-15'),
(8, 8, 91.00, 'Sangat Akuntabel', '2024-01-15'),
(9, 9, 90.00, 'Akuntabel', '2024-01-15'),
(10, 10, 88.00, 'Akuntabel', '2024-01-15'),
(11, 11, 92.00, 'Sangat Akuntabel', '2024-01-20'),
(12, 12, 89.00, 'Akuntabel', '2024-01-20'),
(13, 13, 87.00, 'Akuntabel', '2024-01-20'),
(14, 14, 86.00, 'Cukup Akuntabel', '2024-01-20'),
(15, 15, 90.00, 'Akuntabel', '2024-01-25'),
(16, 16, 94.00, 'Sangat Akuntabel', '2024-01-25'),
(17, 17, 91.00, 'Sangat Akuntabel', '2024-01-25'),
(18, 18, 89.00, 'Akuntabel', '2024-01-25'),
(19, 19, 85.00, 'Cukup Akuntabel', '2024-01-25'),
(20, 20, 93.00, 'Sangat Akuntabel', '2024-01-30'),
(21, 21, 88.00, 'Akuntabel', '2024-01-30'),
(22, 22, 95.00, 'Sangat Akuntabel', '2024-01-30'),
(23, 23, 90.00, 'Akuntabel', '2024-02-01'),
(24, 24, 91.00, 'Sangat Akuntabel', '2024-02-01'),
(25, 25, 87.00, 'Akuntabel', '2024-02-01'),
(26, 26, 89.00, 'Akuntabel', '2024-02-05'),
(27, 27, 92.00, 'Sangat Akuntabel', '2024-02-05'),
(28, 28, 88.00, 'Akuntabel', '2024-02-05'),
(29, 29, 93.00, 'Sangat Akuntabel', '2024-02-10'),
(30, 30, 94.00, 'Sangat Akuntabel', '2024-02-10');

-- --------------------------------------------------------

--
-- Table structure for table `organizations`
--

CREATE TABLE `organizations` (
  `id` int(11) NOT NULL,
  `name` varchar(255) NOT NULL,
  `website` varchar(255) DEFAULT NULL,
  `type` varchar(50) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `organizations`
--

INSERT INTO `organizations` (`id`, `name`, `website`, `type`) VALUES
(1, 'BAZNAS RI', 'https://baznas.go.id', 'BAZNAS'),
(2, 'BAZNAS DKI Jakarta', 'https://baznas.jakarta.go.id', 'BAZNAS'),
(3, 'BAZNAS Jawa Barat', 'https://baznasjabar.org', 'BAZNAS'),
(4, 'BAZNAS Jawa Tengah', 'https://baznasjateng.org', 'BAZNAS'),
(5, 'BAZNAS Jawa Timur', 'https://baznasjatim.or.id', 'BAZNAS'),
(6, 'Dompet Dhuafa', 'https://dompetdhuafa.org', 'LAZ'),
(7, 'Rumah Zakat', 'https://rumahzakat.org', 'LAZ'),
(8, 'LAZISMU', 'https://lazismu.org', 'LAZ'),
(9, 'LAZISNU', 'https://lazisnu.or.id', 'LAZ'),
(10, 'YDSF', 'https://ydsf.org', 'LAZ'),
(11, 'IZI', 'https://izi.or.id', 'LAZ'),
(12, 'BMH', 'https://bmh.or.id', 'LAZ'),
(13, 'Yatim Mandiri', 'https://yatimmandiri.org', 'LAZ'),
(14, 'DT Peduli', 'https://dtpeduli.org', 'LAZ'),
(15, 'PPPA Daarul Quran', 'https://pppa.or.id', 'LAZ'),
(16, 'Al-Azhar Peduli', 'https://alazharpeduli.org', 'LAZ'),
(17, 'Sinergi Foundation', 'https://sinergifoundation.org', 'LAZ'),
(18, 'LAZ Al-Ihsan', 'https://lazal-ihsan.org', 'LAZ'),
(19, 'LMI', 'https://lmi.or.id', 'LAZ'),
(20, 'LAZ Persis', 'https://lazpersis.org', 'LAZ'),
(21, 'Global Zakat', 'https://globalzakat.id', 'LAZ'),
(22, 'BMM', 'https://bmm.or.id', 'LAZ'),
(23, 'Nurul Hayat', 'https://nurulhayat.org', 'LAZ'),
(24, 'Mandiri Amal Insani', 'https://mandiriamalinstitute.org', 'LAZ'),
(25, 'LAZIS PLN', 'https://lazispln.org', 'LAZ'),
(26, 'Pundi Amal SCTV', 'https://pundiamalsctv.org', 'LAZ'),
(27, 'LAZNAS Dewan Dakwah', 'https://laznasdewandakwah.org', 'LAZ'),
(28, 'LAZNAS Chevron', 'https://laznaschevron.org', 'LAZ'),
(29, 'BSM Umat', 'https://bsmumat.or.id', 'LAZ'),
(30, 'Daarut Tauhiid', 'https://daaruttauhiid.org', 'LAZ');

-- --------------------------------------------------------

--
-- Table structure for table `transparency`
--

CREATE TABLE `transparency` (
  `id` int(11) NOT NULL,
  `org_id` int(11) DEFAULT NULL,
  `itranz_score` decimal(5,2) DEFAULT NULL,
  `category` varchar(50) DEFAULT NULL,
  `date` date DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `transparency`
--

INSERT INTO `transparency` (`id`, `org_id`, `itranz_score`, `category`, `date`) VALUES
(1, 1, 95.00, 'Sangat Transparan', '2024-01-10'),
(2, 2, 92.00, 'Sangat Transparan', '2024-01-10'),
(3, 3, 90.00, 'Sangat Transparan', '2024-01-10'),
(4, 4, 88.00, 'Transparan', '2024-01-10'),
(5, 5, 87.00, 'Transparan', '2024-01-10'),
(6, 6, 94.00, 'Sangat Transparan', '2024-01-15'),
(7, 7, 93.00, 'Sangat Transparan', '2024-01-15'),
(8, 8, 89.00, 'Transparan', '2024-01-15'),
(9, 9, 88.00, 'Transparan', '2024-01-15'),
(10, 10, 86.00, 'Transparan', '2024-01-15'),
(11, 11, 90.00, 'Sangat Transparan', '2024-01-20'),
(12, 12, 87.00, 'Transparan', '2024-01-20'),
(13, 13, 85.00, 'Transparan', '2024-01-20'),
(14, 14, 84.00, 'Cukup Transparan', '2024-01-20'),
(15, 15, 89.00, 'Transparan', '2024-01-25'),
(16, 16, 91.00, 'Sangat Transparan', '2024-01-25'),
(17, 17, 88.00, 'Transparan', '2024-01-25'),
(18, 18, 86.00, 'Transparan', '2024-01-25'),
(19, 19, 83.00, 'Cukup Transparan', '2024-01-25'),
(20, 20, 90.00, 'Sangat Transparan', '2024-01-30'),
(21, 21, 85.00, 'Transparan', '2024-01-30'),
(22, 22, 92.00, 'Sangat Transparan', '2024-01-30'),
(23, 23, 87.00, 'Transparan', '2024-02-01'),
(24, 24, 88.00, 'Transparan', '2024-02-01'),
(25, 25, 84.00, 'Cukup Transparan', '2024-02-01'),
(26, 26, 86.00, 'Transparan', '2024-02-05'),
(27, 27, 89.00, 'Transparan', '2024-02-05'),
(28, 28, 85.00, 'Transparan', '2024-02-05'),
(29, 29, 90.00, 'Sangat Transparan', '2024-02-10'),
(30, 30, 91.00, 'Sangat Transparan', '2024-02-10');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `accountability`
--
ALTER TABLE `accountability`
  ADD PRIMARY KEY (`id`),
  ADD KEY `org_id` (`org_id`);

--
-- Indexes for table `organizations`
--
ALTER TABLE `organizations`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `transparency`
--
ALTER TABLE `transparency`
  ADD PRIMARY KEY (`id`),
  ADD KEY `org_id` (`org_id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `accountability`
--
ALTER TABLE `accountability`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=31;

--
-- AUTO_INCREMENT for table `organizations`
--
ALTER TABLE `organizations`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=31;

--
-- AUTO_INCREMENT for table `transparency`
--
ALTER TABLE `transparency`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=31;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `accountability`
--
ALTER TABLE `accountability`
  ADD CONSTRAINT `accountability_ibfk_1` FOREIGN KEY (`org_id`) REFERENCES `organizations` (`id`);

--
-- Constraints for table `transparency`
--
ALTER TABLE `transparency`
  ADD CONSTRAINT `transparency_ibfk_1` FOREIGN KEY (`org_id`) REFERENCES `organizations` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
