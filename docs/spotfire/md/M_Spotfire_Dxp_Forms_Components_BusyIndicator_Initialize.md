# BusyIndicatorInitialize Method

| BusyIndicatorInitialize Method | Spotfire 15.1 API Reference |
| --- | --- |
Initializes the component with an owner and a model.Namespace:[Spotfire.Dxp.Forms.Components](N_Spotfire_Dxp_Forms_Components.md)Assembly:Spotfire.Dxp.Forms (in Spotfire.Dxp.Forms.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void Initialize( Control owner, VisualContent model )
```

##### Parameters
ownerType:System.Windows.FormsControlThe owner.modelType:[Spotfire.Dxp.Application.VisualsVisualContent](T_Spotfire_Dxp_Application_Visuals_VisualContent.md)The model.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if this method already has been called. |

## Remarks

---
This method can only be called once.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[BusyIndicator Class](T_Spotfire_Dxp_Forms_Components_BusyIndicator.md)[Spotfire.Dxp.Forms.Components Namespace](N_Spotfire_Dxp_Forms_Components.md)