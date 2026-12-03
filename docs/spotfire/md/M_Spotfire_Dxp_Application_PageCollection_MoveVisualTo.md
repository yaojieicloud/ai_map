# PageCollectionMoveVisualTo Method

| PageCollectionMoveVisualTo Method | Spotfire 15.1 API Reference |
| --- | --- |
Moves a visual from its current[Page](T_Spotfire_Dxp_Application_Page.md)to a new

            page.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PageCollection Class](T_Spotfire_Dxp_Application_PageCollection.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)