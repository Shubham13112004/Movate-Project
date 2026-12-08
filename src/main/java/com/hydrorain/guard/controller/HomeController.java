package com.hydrorain.guard.controller;

import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.GetMapping;

@Controller
public class HomeController {
    private final com.hydrorain.guard.service.AssessmentStore assessmentStore;
    private final com.hydrorain.guard.service.ReportDataService reportDataService;
    public HomeController(com.hydrorain.guard.service.AssessmentStore assessmentStore, com.hydrorain.guard.service.ReportDataService reportDataService) { this.assessmentStore = assessmentStore; this.reportDataService=reportDataService; }
    @GetMapping("/")
    public String home(org.springframework.ui.Model model) {
        model.addAttribute("assessments", assessmentStore.all());
        return "index";
    }

    @GetMapping("/assistant") public String assistant() { return "assistant"; }
    @GetMapping("/rainfall") public String rainfall() { return "rainfall"; }
    @GetMapping("/knowledge") public String knowledge() { return "knowledge"; }
    @GetMapping("/report/{id}") public String report(@org.springframework.web.bind.annotation.PathVariable long id, org.springframework.ui.Model model) {
        model.addAllAttributes(reportDataService.build(id)); return "report";
    }
}
