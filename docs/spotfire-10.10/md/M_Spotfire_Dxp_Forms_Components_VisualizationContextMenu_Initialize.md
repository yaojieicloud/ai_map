# VisualizationContextMenuInitialize Method

| VisualizationContextMenuInitialize Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Initializes the component with an owner and a model.Namespace:[Spotfire.Dxp.Forms.Components](N_Spotfire_Dxp_Forms_Components.md)Assembly:Spotfire.Dxp.Forms (in Spotfire.Dxp.Forms.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void Initialize( Control owner, CustomVisualization model )
```

##### Parameters
ownerType:System.Windows.FormsControlThe owner.modelType:[Spotfire.Dxp.Application.ExtensionCustomVisualization](T_Spotfire_Dxp_Application_Extension_CustomVisualization.md)The model.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if this method already has been called. |
| ArgumentNullException | Thrown ifownerisnull. |
| ArgumentNullException | Thrown ifmodelisnull. |

## Remarks

---
This method can only be called once.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[VisualizationContextMenu Class](T_Spotfire_Dxp_Forms_Components_VisualizationContextMenu.md)[Spotfire.Dxp.Forms.Components Namespace](N_Spotfire_Dxp_Forms_Components.md)