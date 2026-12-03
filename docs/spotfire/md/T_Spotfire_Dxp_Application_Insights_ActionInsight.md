# ActionInsight Class

| ActionInsight Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents an insight with a delegate action that is invoked on the application thread

            when the user selects it. This is the C# extension API counterpart to[ActionModInsight](T_Spotfire_Dxp_Application_Insights_ActionModInsight.md),

            which is used by action mods.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Application.InsightsInsightBase](T_Spotfire_Dxp_Application_Insights_InsightBase.md)[Spotfire.Dxp.Application.InsightsAgentInsight](T_Spotfire_Dxp_Application_Insights_AgentInsight.md)[Spotfire.Dxp.Application.InsightsActionInsightBase](T_Spotfire_Dxp_Application_Insights_ActionInsightBase.md)Spotfire.Dxp.Application.InsightsActionInsightNamespace:[Spotfire.Dxp.Application.Insights](N_Spotfire_Dxp_Application_Insights.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class ActionInsight : ActionInsightBase
```

The ActionInsight type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [ActionInsight](M_Spotfire_Dxp_Application_Insights_ActionInsight__ctor.md) | Initializes a new instance of the ActionInsight class. |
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
## Remarks

---

The delegate receives the live Document on the application thread. Document nodes obtained during insight computation (on the background thread with snapshot access) are snapshot nodes and must not be captured directly in the delegate closure. Use DocumentNodeHandleT to safely bridge document nodes from the computation phase to the application thread.

## Version Information

---

##### 
Supported in: 15.1, 15.0
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Insights Namespace](N_Spotfire_Dxp_Application_Insights.md)