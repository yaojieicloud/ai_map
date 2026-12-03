# BusyIndicatorDelayMilliseconds Property

| BusyIndicatorDelayMilliseconds Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the time in milliseconds before this[BusyIndicator](T_Spotfire_Dxp_Forms_Components_BusyIndicator.md)should indicate busy state.

            Default is 2000 ms.Namespace:[Spotfire.Dxp.Forms.Components](N_Spotfire_Dxp_Forms_Components.md)Assembly:Spotfire.Dxp.Forms (in Spotfire.Dxp.Forms.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[DefaultValueAttribute(2000)] public int DelayMilliseconds { get; set; }
```

##### Property Value
Type:Int32
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if setting is attempted before[Initialize(Control, VisualContent)](M_Spotfire_Dxp_Forms_Components_BusyIndicator_Initialize.md)has been called. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[BusyIndicator Class](T_Spotfire_Dxp_Forms_Components_BusyIndicator.md)[Spotfire.Dxp.Forms.Components Namespace](N_Spotfire_Dxp_Forms_Components.md)