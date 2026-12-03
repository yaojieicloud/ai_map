# VisualizationContextMenuInitialize Method

| VisualizationContextMenuInitialize Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Initializes the component with an owner and a model.Namespace:[Spotfire.Dxp.Forms.Components](N_Spotfire_Dxp_Forms_Components.md)Assembly:Spotfire.Dxp.Forms (in Spotfire.Dxp.Forms.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[VisualizationContextMenu Class](T_Spotfire_Dxp_Forms_Components_VisualizationContextMenu.md)[Spotfire.Dxp.Forms.Components Namespace](N_Spotfire_Dxp_Forms_Components.md)