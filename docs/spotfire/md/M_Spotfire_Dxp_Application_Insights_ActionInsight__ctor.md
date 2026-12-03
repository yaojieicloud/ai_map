# ActionInsight Constructor

| ActionInsight Constructor | Spotfire 15.1 API Reference |
| --- | --- |
Initializes a new instance of the[ActionInsight](T_Spotfire_Dxp_Application_Insights_ActionInsight.md)class.Namespace:[Spotfire.Dxp.Application.Insights](N_Spotfire_Dxp_Application_Insights.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public ActionInsight( string title, string explanation, Action<Document> action, InsightImage image = null, bool wrapInTransaction = true )
```

##### Parameters
titleType:SystemStringThe insight title.explanationType:SystemStringThe insight explanation.actionType:SystemAction[Document](T_Spotfire_Dxp_Application_Document.md)The delegate to invoke on the application thread when this insight is selected.

            The[Document](T_Spotfire_Dxp_Application_Document.md)parameter is the live document instance.image(Optional)Type:[Spotfire.Dxp.Application.InsightsInsightImage](T_Spotfire_Dxp_Application_Insights_InsightImage.md)The image settings, ornullfor no image.[ActionIcon](M_Spotfire_Dxp_Application_Insights_InsightImage_ActionIcon.md)is not supported by[ActionInsight](T_Spotfire_Dxp_Application_Insights_ActionInsight.md).wrapInTransaction(Optional)Type:SystemBooleanWhether the action should be wrapped in a transaction.
## Version Information

---

##### 
Supported in: 15.1, 15.0
## See Also

---

##### Reference
[ActionInsight Class](T_Spotfire_Dxp_Application_Insights_ActionInsight.md)[Spotfire.Dxp.Application.Insights Namespace](N_Spotfire_Dxp_Application_Insights.md)