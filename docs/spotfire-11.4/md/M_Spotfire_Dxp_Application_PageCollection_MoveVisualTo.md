# PageCollectionMoveVisualTo Method

| PageCollectionMoveVisualTo Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Moves a visual from its current[Page](T_Spotfire_Dxp_Application_Page.md)to a new

            page.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void MoveVisualTo( Visual visualPanel, Page page )
```

##### Parameters
visualPanelType:[Spotfire.Dxp.ApplicationVisual](T_Spotfire_Dxp_Application_Visual.md)The visual to move.pageType:[Spotfire.Dxp.ApplicationPage](T_Spotfire_Dxp_Application_Page.md)The page to move the visual to.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | ifvisualPanelorpageisnull. |
| ArgumentException | if eithervisualPanelorpageare not part of the current document. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PageCollection Class](T_Spotfire_Dxp_Application_PageCollection.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)