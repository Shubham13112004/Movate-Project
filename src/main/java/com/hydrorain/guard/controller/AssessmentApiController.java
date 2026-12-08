package com.hydrorain.guard.controller;

import com.hydrorain.guard.dto.AssessmentForm;
import com.hydrorain.guard.service.AssessmentStore;
import com.hydrorain.guard.service.RainwaterCalculationService;
import com.hydrorain.guard.service.SolutionComparisonService;
import jakarta.validation.Valid;
import org.springframework.web.bind.annotation.*;
import org.springframework.http.HttpHeaders;
import org.springframework.http.MediaType;
import org.springframework.http.ResponseEntity;
import org.thymeleaf.TemplateEngine;
import org.thymeleaf.context.Context;

@RestController
@RequestMapping("/api/assessments")
public class AssessmentApiController {
    private final AssessmentStore store;
    private final RainwaterCalculationService calculator;
    private final SolutionComparisonService comparison;
    private final TemplateEngine templateEngine;
    private final com.hydrorain.guard.service.ReportDataService reportDataService;
    public AssessmentApiController(AssessmentStore store, RainwaterCalculationService calculator, SolutionComparisonService comparison, TemplateEngine templateEngine, com.hydrorain.guard.service.ReportDataService reportDataService) {
        this.store=store; this.calculator=calculator; this.comparison=comparison; this.templateEngine=templateEngine; this.reportDataService=reportDataService;
    }
    @GetMapping public Object list() { return store.all(); }
    @GetMapping("/{id}") public Object get(@PathVariable long id) { return store.get(id); }
    @PostMapping public Object create(@Valid @RequestBody AssessmentForm form) {
        var result=calculator.calculate(form); var saved=store.save(form,result);
        return java.util.Map.of("assessment",saved,"calculation",result,"solutions",comparison.compare(form));
    }
    @PostMapping("/compare") public Object compare(@Valid @RequestBody AssessmentForm form) { return comparison.compare(form); }
    @GetMapping(value="/{id}/report", produces="text/html") public ResponseEntity<String> downloadReport(@PathVariable long id) {
        var context=new Context(); context.setVariables(reportDataService.build(id));
        String html=templateEngine.process("report",context);
        return ResponseEntity.ok().contentType(MediaType.TEXT_HTML).header(HttpHeaders.CONTENT_DISPOSITION,"attachment; filename=hydro-rain-guard-assessment-"+id+".html").body(html);
    }
}
