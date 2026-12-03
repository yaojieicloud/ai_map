# VisualizationContextMenuShow Method

| VisualizationContextMenuShow Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Shows this context menu, upon raising[Populate](E_Spotfire_Dxp_Forms_Components_VisualizationContextMenu_Populate.md).Namespace:[Spotfire.Dxp.Forms.Components](N_Spotfire_Dxp_Forms_Components.md)Assembly:Spotfire.Dxp.Forms (in Spotfire.Dxp.Forms.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void Show( Point clientCoordinate )
```

##### Parameters
clientCoordinateType:System.DrawingPointThe location of the context menu, in the owner's coordinates.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if[Initialize(Control, CustomVisualization)](M_Spotfire_Dxp_Forms_Components_VisualizationContextMenu_Initialize.md)not has been called. |

## Remarks

---
If the resulting context menu is empty, nothing will be shown.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[VisualizationContextMenu Class](T_Spotfire_Dxp_Forms_Components_VisualizationContextMenu.md)[Spotfire.Dxp.Forms.Components Namespace](N_Spotfire_Dxp_Forms_Components.md)