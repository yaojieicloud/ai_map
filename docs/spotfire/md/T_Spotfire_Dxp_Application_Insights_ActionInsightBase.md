# ActionInsightBase Class

| ActionInsightBase Class | Spotfire 15.1 API Reference |
| --- | --- |
Base class for agent findings that the panel presents directly as a card with a title, explanation,

            and optional image. Most subclasses execute an action when the user selects them (see[ActionInsight](T_Spotfire_Dxp_Application_Insights_ActionInsight.md)and[ActionModInsight](T_Spotfire_Dxp_Application_Insights_ActionModInsight.md));[TextInsight](T_Spotfire_Dxp_Application_Insights_TextInsight.md)is purely

            informational and has no action.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Application.InsightsInsightBase](T_Spotfire_Dxp_Application_Insights_InsightBase.md)[Spotfire.Dxp.Application.InsightsAgentInsight](T_Spotfire_Dxp_Application_Insights_AgentInsight.md)Spotfire.Dxp.Application.InsightsActionInsightBase[Spotfire.Dxp.Application.InsightsActionInsight](T_Spotfire_Dxp_Application_Insights_ActionInsight.md)[Spotfire.Dxp.Application.InsightsActionModInsight](T_Spotfire_Dxp_Application_Insights_ActionModInsight.md)[Spotfire.Dxp.Application.InsightsTextInsight](T_Spotfire_Dxp_Application_Insights_TextInsight.md)Namespace:[Spotfire.Dxp.Application.Insights](N_Spotfire_Dxp_Application_Insights.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract class ActionInsightBase : AgentInsight
```

The ActionInsightBase type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Explanation](P_Spotfire_Dxp_Application_Insights_ActionInsightBase_Explanation.md) | Gets the insight explanation. |
|   | [Id](P_Spotfire_Dxp_Application_Insights_InsightBase_Id.md) | Gets the identifier of the insight.(Inherited from[InsightBase](T_Spotfire_Dxp_Application_Insights_InsightBase.md).) |
|   | [Image](P_Spotfire_Dxp_Application_Insights_ActionInsightBase_Image.md) | Gets the icon settings for this insight. |
|   | [Title](P_Spotfire_Dxp_Application_Insights_ActionInsightBase_Title.md) | Gets the insight title. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---

For subclasses that carry an action, the delegate receives the live Document on the application thread. Document nodes obtained during insight computation (on the background thread with snapshot access) are snapshot nodes and must not be captured directly in the delegate closure. Use DocumentNodeHandleT to safely bridge document nodes from the computation phase to the application thread.

## Version Information

---

##### 
Supported in: 15.1, 15.0
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Insights Namespace](N_Spotfire_Dxp_Application_Insights.md)