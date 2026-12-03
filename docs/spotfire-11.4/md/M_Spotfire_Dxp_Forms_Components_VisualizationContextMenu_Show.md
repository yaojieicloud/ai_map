# VisualizationContextMenuShow Method

| VisualizationContextMenuShow Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Shows this context menu, upon raising[Populate](E_Spotfire_Dxp_Forms_Components_VisualizationContextMenu_Populate.md).Namespace:[Spotfire.Dxp.Forms.Components](N_Spotfire_Dxp_Forms_Components.md)Assembly:Spotfire.Dxp.Forms (in Spotfire.Dxp.Forms.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[VisualizationContextMenu Class](T_Spotfire_Dxp_Forms_Components_VisualizationContextMenu.md)[Spotfire.Dxp.Forms.Components Namespace](N_Spotfire_Dxp_Forms_Components.md)