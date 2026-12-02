CREATE TABLE IF NOT EXISTS resume_analysis (
    id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    candidate_name VARCHAR(255) NOT NULL,
    resume_filename VARCHAR(255) NOT NULL,
    job_role VARCHAR(255) NOT NULL,
    job_description LONGTEXT NOT NULL,
    resume_text LONGTEXT NOT NULL,
    analysis_report LONGTEXT NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id)
) ENGINE=InnoDB
  DEFAULT CHARACTER SET=utf8mb4
  COLLATE=utf8mb4_unicode_ci;
