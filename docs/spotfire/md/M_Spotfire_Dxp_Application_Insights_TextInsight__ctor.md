# TextInsight Constructor

| TextInsight Constructor | Spotfire 15.1 API Reference |
| --- | --- |
Initializes a new instance of the[TextInsight](T_Spotfire_Dxp_Application_Insights_TextInsight.md)class.Namespace:[Spotfire.Dxp.Application.Insights](N_Spotfire_Dxp_Application_Insights.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public TextInsight( string title, string explanation, InsightImage image = null )
```

##### Parameters
titleType:SystemStringThe insight title.explanationType:SystemStringThe insight explanation.image(Optional)Type:[Spotfire.Dxp.Application.InsightsInsightImage](T_Spotfire_Dxp_Application_Insights_InsightImage.md)An optional static icon to show beside the text, ornullfor none. Only an inline icon is

            supported —[CustomIcon(String)](M_Spotfire_Dxp_Application_Insights_InsightImage_CustomIcon.md)or[InsightIcon](M_Spotfire_Dxp_Application_Insights_InsightImage_InsightIcon.md). A live

            preview or action-mod icon needs an action to render, and a binary preview is not shown on a

            non-actionable finding; all three are rejected.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | imageis not an inline icon a[TextInsight](T_Spotfire_Dxp_Application_Insights_TextInsight.md)can render. |

## Version Information

---

##### 
Supported in: 15.1
## See Also

---

##### Reference
[TextInsight Class](T_Spotfire_Dxp_Application_Insights_TextInsight.md)[Spotfire.Dxp.Application.Insights Namespace](N_Spotfire_Dxp_Application_Insights.md)