# UserInteractionPromptUser Method (String, UserQuestionOption)

| UserInteractionPromptUser Method (String, UserQuestionOption) | Spotfire 15.1 API Reference |
| --- | --- |
Prompts the user with a question and returns the user's response as a string.Namespace:[Spotfire.Dxp.Application.Insights](N_Spotfire_Dxp_Application_Insights.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract string PromptUser( string question, params UserQuestionOption[] options )
```

##### Parameters
questionType:SystemStringThe question to display to the user. Cannot be null or empty.optionsType:[Spotfire.Dxp.Application.InsightsUserQuestionOption](T_Spotfire_Dxp_Application_Insights_UserQuestionOption.md)The options to display.
##### Return Value
Type:StringA string containing the user's response. Returns null if the user cancels the prompt.
## Version Information

---

##### 
Supported in: 15.1, 15.0
## See Also

---

##### Reference
[UserInteraction Class](T_Spotfire_Dxp_Application_Insights_UserInteraction.md)PromptUser Overload[Spotfire.Dxp.Application.Insights Namespace](N_Spotfire_Dxp_Application_Insights.md)