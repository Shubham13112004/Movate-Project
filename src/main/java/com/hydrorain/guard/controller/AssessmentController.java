package com.hydrorain.guard.controller;

import jakarta.validation.Valid;
import org.springframework.validation.BindingResult;
import com.hydrorain.guard.dto.AssessmentForm;
import com.hydrorain.guard.service.RainwaterCalculationService;
import com.hydrorain.guard.service.AssessmentStore;
import com.hydrorain.guard.service.SolutionComparisonService;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.ModelAttribute;

@Controller
public class AssessmentController {

    private final RainwaterCalculationService calculationService;
    private final AssessmentStore assessmentStore;
    private final SolutionComparisonService solutionComparisonService;

    public AssessmentController(RainwaterCalculationService calculationService, AssessmentStore assessmentStore, SolutionComparisonService solutionComparisonService) {
        this.calculationService = calculationService;
        this.assessmentStore = assessmentStore;
        this.solutionComparisonService = solutionComparisonService;
    }

    @GetMapping("/assessment")
    public String showAssessmentForm(Model model) {
        model.addAttribute("assessmentForm", new AssessmentForm());
        return "assessment";
    }

    @PostMapping("/assessment")
    public String submitAssessment(
            @Valid @ModelAttribute("assessmentForm")
            AssessmentForm assessmentForm,
            BindingResult bindingResult,
            Model model) {

        if (bindingResult.hasErrors()) {
            return "assessment";
        }

        var result = calculationService.calculate(assessmentForm);
        var saved = assessmentStore.save(assessmentForm, result);

        model.addAttribute("submittedForm", assessmentForm);
        model.addAttribute("calculationResult", result);
        model.addAttribute("assessmentId", saved.getId());
        model.addAttribute("solutions", solutionComparisonService.compare(assessmentForm));

        return "assessment-result";
    }

    @org.springframework.web.bind.annotation.GetMapping("/history")
    public String history(Model model) {
        model.addAttribute("assessments", assessmentStore.all());
        return "history";
    }
}
