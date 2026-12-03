# VisualizationContextMenuShow Method

| VisualizationContextMenuShow Method | Spotfire 15.1 API Reference |
| --- | --- |
Shows this context menu, upon raising[Populate](E_Spotfire_Dxp_Forms_Components_VisualizationContextMenu_Populate.md).Namespace:[Spotfire.Dxp.Forms.Components](N_Spotfire_Dxp_Forms_Components.md)Assembly:Spotfire.Dxp.Forms (in Spotfire.Dxp.Forms.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[VisualizationContextMenu Class](T_Spotfire_Dxp_Forms_Components_VisualizationContextMenu.md)[Spotfire.Dxp.Forms.Components Namespace](N_Spotfire_Dxp_Forms_Components.md)