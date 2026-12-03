# TextInsight Class

| TextInsight Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents an informational finding that presents text only and has no action to apply. Unlike[ActionInsight](T_Spotfire_Dxp_Application_Insights_ActionInsight.md)and[ActionModInsight](T_Spotfire_Dxp_Application_Insights_ActionModInsight.md)it is not interactive: the panel

            renders its title and explanation as plain text, without a hover effect, pointer cursor, tooltip,

            or click-to-apply behaviour. It may still carry a static[InsightImage](T_Spotfire_Dxp_Application_Insights_InsightImage.md)icon as a visual

            cue (for example to highlight a pattern). Use it for findings that report an answer (for example a

            how-to or documentation answer) rather than a change to the document.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Application.InsightsInsightBase](T_Spotfire_Dxp_Application_Insights_InsightBase.md)[Spotfire.Dxp.Application.InsightsAgentInsight](T_Spotfire_Dxp_Application_Insights_AgentInsight.md)[Spotfire.Dxp.Application.InsightsActionInsightBase](T_Spotfire_Dxp_Application_Insights_ActionInsightBase.md)Spotfire.Dxp.Application.InsightsTextInsightNamespace:[Spotfire.Dxp.Application.Insights](N_Spotfire_Dxp_Application_Insights.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class TextInsight : ActionInsightBase
```

The TextInsight type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [TextInsight](M_Spotfire_Dxp_Application_Insights_TextInsight__ctor.md) | Initializes a new instance of the TextInsight class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Explanation](P_Spotfire_Dxp_Application_Insights_ActionInsightBase_Explanation.md) | Gets the insight explanation.(Inherited from[ActionInsightBase](T_Spotfire_Dxp_Application_Insights_ActionInsightBase.md).) |
|   | [Id](P_Spotfire_Dxp_Application_Insights_InsightBase_Id.md) | Gets the identifier of the insight.(Inherited from[InsightBase](T_Spotfire_Dxp_Application_Insights_InsightBase.md).) |
|   | [Image](P_Spotfire_Dxp_Application_Insights_ActionInsightBase_Image.md) | Gets the icon settings for this insight.(Inherited from[ActionInsightBase](T_Spotfire_Dxp_Application_Insights_ActionInsightBase.md).) |
|   | [Title](P_Spotfire_Dxp_Application_Insights_ActionInsightBase_Title.md) | Gets the insight title.(Inherited from[ActionInsightBase](T_Spotfire_Dxp_Application_Insights_ActionInsightBase.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Insights Namespace](N_Spotfire_Dxp_Application_Insights.md)