% ============================================
% CAR TROUBLESHOOTER EXPERT SYSTEM
% Knowledge Base
% ============================================

:- dynamic symptom_observed/1.

% ===== DIAGNOSIS RULES =====

% Battery/Electrical issues
diagnose(dead_battery, 95) :-
    symptom_observed(no_lights),
    symptom_observed(no_crank),
    symptom_observed(click_sound).

diagnose(bad_alternator, 90) :-
    symptom_observed(dim_lights),
    symptom_observed(battery_warning),
    symptom_observed(slow_crank).

diagnose(bad_starter, 85) :-
    symptom_observed(click_sound),
    symptom_observed(no_crank),
    \+ symptom_observed(no_lights).

% Engine issues
diagnose(no_fuel, 95) :-
    symptom_observed(cranks_no_start).

diagnose(spark_plugs_failed, 90) :-
    symptom_observed(misfires),
    symptom_observed(rough_idle).

diagnose(vacuum_leak, 85) :-
    symptom_observed(rough_idle),
    symptom_observed(hissing_sound).

% Cooling issues
diagnose(overheating, 90) :-
    symptom_observed(overheating),
    symptom_observed(steam_from_hood).

diagnose(low_coolant, 85) :-
    symptom_observed(overheating).

% ===== TEST FUNCTIONS =====

test_battery :-
    retractall(symptom_observed(_)),
    assertz(symptom_observed(no_lights)),
    assertz(symptom_observed(no_crank)),
    assertz(symptom_observed(click_sound)),
    diagnose(Fault, Confidence),
    write('================================='), nl,
    write('TEST RESULT'), nl,
    write('================================='), nl,
    format('Diagnosis: ~w', [Fault]), nl,
    format('Confidence: ~w%', [Confidence]), nl.

test_alternator :-
    retractall(symptom_observed(_)),
    assertz(symptom_observed(dim_lights)),
    assertz(symptom_observed(battery_warning)),
    assertz(symptom_observed(slow_crank)),
    diagnose(Fault, Confidence),
    write('================================='), nl,
    write('TEST RESULT'), nl,
    write('================================='), nl,
    format('Diagnosis: ~w', [Fault]), nl,
    format('Confidence: ~w%', [Confidence]), nl.

test_no_fuel :-
    retractall(symptom_observed(_)),
    assertz(symptom_observed(cranks_no_start)),
    diagnose(Fault, Confidence),
    write('================================='), nl,
    write('TEST RESULT'), nl,
    write('================================='), nl,
    format('Diagnosis: ~w', [Fault]), nl,
    format('Confidence: ~w%', [Confidence]), nl.

% ===== HELPER FUNCTIONS =====

help :-
    write('================================='), nl,
    write('AVAILABLE SYMPTOMS'), nl,
    write('================================='), nl,
    write('Electrical: no_lights, dim_lights, no_crank, click_sound'), nl,
    write('           battery_warning, slow_crank'), nl,
    write('Engine: cranks_no_start, misfires, rough_idle, hissing_sound'), nl,
    write('Cooling: overheating, steam_from_hood'), nl,
    nl,
    write('HOW TO USE:'), nl,
    write('1. Add symptoms: symptom_observed(symptom_name).'), nl,
    write('2. Run diagnosis: diagnose(Fault, Confidence).'), nl,
    write('3. Run tests: test_battery., test_alternator., etc.'), nl.

clear_symptoms :-
    retractall(symptom_observed(_)),
    write('All symptoms cleared.'), nl.

% ===== INTERACTIVE MODE =====

interactive :-
    write('================================='), nl,
    write('CAR TROUBLESHOOTER - INTERACTIVE MODE'), nl,
    write('================================='), nl,
    write('Enter symptoms (type "done" to finish):'), nl,
    collect_symptoms,
    diagnose(Fault, Confidence),
    display_result(Fault, Confidence).

collect_symptoms :-
    write('Symptom: '),
    read(Symptom),
    Symptom \= done,
    assertz(symptom_observed(Symptom)),
    collect_symptoms.
collect_symptoms.

display_result(Fault, Confidence) :-
    nl, write('================================='), nl,
    write('DIAGNOSIS RESULT'), nl,
    write('================================='), nl,
    format('Primary Fault: ~w', [Fault]), nl,
    format('Confidence: ~w%', [Confidence]), nl,
    write('================================='), nl.
