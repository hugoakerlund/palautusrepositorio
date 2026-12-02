*** Settings ***
Library    Process
Library    RequestsLibrary
Suite Setup    Start Web App
Suite Teardown    Stop Web App

*** Variables ***
${BASE_URL}    http://127.0.0.1:5001

*** Test Cases ***
Landing Page Shows Game Modes
    ${response}=    GET On Session    game    /
    Should Contain    ${response.text}    Kivi, paperi, sakset
    Should Contain    ${response.text}    Kaksi pelaajaa
    Should Contain    ${response.text}    Tekoäly
    Should Contain    ${response.text}    Parannettu tekoäly

Two Player Round Updates Score
    Start Game    a
    Play Round    k    s
    ${response}=    GET On Session    game    /
    Should Contain    ${response.text}    Sinä 1 – 0 vastustaja
    Should Contain    ${response.text}    Aiemmat siirrot
    Should Contain    ${response.text}    <li>Kivi – Sakset</li>

Move History Shows Every Round In Order
    Start Game    a
    Play Round    k    s
    Play Round    p    k
    Play Round    s    p
    ${response}=    GET On Session    game    /
    Should Contain    ${response.text}    <li>Kivi – Sakset</li>
    Should Contain    ${response.text}    <li>Paperi – Kivi</li>
    Should Contain    ${response.text}    <li>Sakset – Paperi</li>

Basic AI Round Updates Score
    Start Game    b
    Play Round    k
    ${response}=    GET On Session    game    /
    Should Contain    ${response.text}    Sinä 0 – 1 vastustaja
    Should Contain    ${response.text}    <li>Kivi – Paperi</li>

Improved AI Round Is Playable
    Start Game    c
    Play Round    k
    ${response}=    GET On Session    game    /
    Should Contain    ${response.text}    <li>Kivi – Kivi</li>

Reset Clears Score And Keeps Selected Mode
    Start Game    a
    Play Round    k    s
    ${form}=    Create Dictionary    action=reset
    ${reset}=    POST On Session    game    /    data=${form}    expected_status=anything
    ${response}=    GET On Session    game    /
    Should Contain    ${response.text}    Kaksi pelaajaa
    Should Contain    ${response.text}    Sinä 0 – 0 vastustaja

Game Ends When A Player Wins Five Rounds
    Start Game    a
    Repeat Keyword    5 times    Play Round    k    s
    ${response}=    GET On Session    game    /
    Should Contain    ${response.text}    Sinä 5 – 0 vastustaja
    Should Contain    ${response.text}    Sinä voitit! Peli päättyi.
    Should Not Contain    ${response.text}    Pelaa kierros
    Play Round    k    s
    ${response}=    GET On Session    game    /
    Should Contain    ${response.text}    Sinä 5 – 0 vastustaja

*** Keywords ***
Start Web App
    ${server}=    Start Process    uv    run    flask    --app    src/web.py    run    --host    127.0.0.1    --port    5001    cwd=${CURDIR}/..    stdout=${TEMPDIR}${/}kps-web-test.log    stderr=STDOUT
    Set Suite Variable    ${SERVER}    ${server}
    Create Session    game    ${BASE_URL}
    Wait Until Keyword Succeeds    15x    1s    Server Should Be Ready

Stop Web App
    Terminate Process    ${SERVER}    kill=True

Server Should Be Ready
    ${response}=    GET On Session    game    /health
    Should Be Equal As Integers    ${response.status_code}    200

Start Game
    [Arguments]    ${mode}
    ${form}=    Create Dictionary    action=start    mode=${mode}
    POST On Session    game    /    data=${form}    expected_status=anything

Play Round
    [Arguments]    ${player_move}    ${opponent_move}=${EMPTY}
    IF    '${opponent_move}' == '${EMPTY}'
        ${form}=    Create Dictionary    action=play    player_move=${player_move}
    ELSE
        ${form}=    Create Dictionary    action=play    player_move=${player_move}    opponent_move=${opponent_move}
    END
    POST On Session    game    /    data=${form}    expected_status=anything
