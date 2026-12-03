# BusyIndicatorDelayMilliseconds Property

| BusyIndicatorDelayMilliseconds Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the time in milliseconds before this[BusyIndicator](T_Spotfire_Dxp_Forms_Components_BusyIndicator.md)should indicate busy state.

            Default is 2000 ms.Namespace:[Spotfire.Dxp.Forms.Components](N_Spotfire_Dxp_Forms_Components.md)Assembly:Spotfire.Dxp.Forms (in Spotfire.Dxp.Forms.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[BusyIndicator Class](T_Spotfire_Dxp_Forms_Components_BusyIndicator.md)[Spotfire.Dxp.Forms.Components Namespace](N_Spotfire_Dxp_Forms_Components.md)