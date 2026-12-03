# PageCollectionMoveVisualTo Method

| PageCollectionMoveVisualTo Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Moves a visual from its current[Page](T_Spotfire_Dxp_Application_Page.md)to a new

            page.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[PageCollection Class](T_Spotfire_Dxp_Application_PageCollection.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)