# BusyIndicatorDelayMilliseconds Property

| BusyIndicatorDelayMilliseconds Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the time in milliseconds before this[BusyIndicator](T_Spotfire_Dxp_Forms_Components_BusyIndicator.md)should indicate busy state.

            Default is 2000 ms.Namespace:[Spotfire.Dxp.Forms.Components](N_Spotfire_Dxp_Forms_Components.md)Assembly:Spotfire.Dxp.Forms (in Spotfire.Dxp.Forms.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[BusyIndicator Class](T_Spotfire_Dxp_Forms_Components_BusyIndicator.md)[Spotfire.Dxp.Forms.Components Namespace](N_Spotfire_Dxp_Forms_Components.md)