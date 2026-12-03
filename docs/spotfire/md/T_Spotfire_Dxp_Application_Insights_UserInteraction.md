# UserInteraction Class

| UserInteraction Class | Spotfire 15.1 API Reference |
| --- | --- |
Provides methods for an insight agent to interact with the user, including reporting progress and prompting for input.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.InsightsUserInteractionNamespace:[Spotfire.Dxp.Application.Insights](N_Spotfire_Dxp_Application_Insights.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract class UserInteraction
```

The UserInteraction type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [UserInteraction](M_Spotfire_Dxp_Application_Insights_UserInteraction__ctor.md) |   |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | [GetTools](M_Spotfire_Dxp_Application_Insights_UserInteraction_GetTools.md) | Creates a flat list of available user interaction tools for the AI model. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [PromptUser(String)](M_Spotfire_Dxp_Application_Insights_UserInteraction_PromptUser.md) | Prompts the user with a question and returns the user's response as a string. |
|   | [PromptUser(String, UserQuestionOption)](M_Spotfire_Dxp_Application_Insights_UserInteraction_PromptUser_1.md) | Prompts the user with a question and returns the user's response as a string. |
|   | [ReportProgress](M_Spotfire_Dxp_Application_Insights_UserInteraction_ReportProgress.md) | Reports progress to the user. The progress string can be displayed in the UI to inform the user about the current state of an operation or task. This method allows insights to provide feedback to the user about ongoing processes. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Insights Namespace](N_Spotfire_Dxp_Application_Insights.md)