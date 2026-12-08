package com.hydrorain.guard.repository;

import com.hydrorain.guard.entity.AssessmentRecord;
import org.springframework.data.jpa.repository.JpaRepository;

public interface AssessmentRepository extends JpaRepository<AssessmentRecord, Long> { }
