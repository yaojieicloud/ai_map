# DocumentOperationIsBroken Property

| DocumentOperationIsBroken Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets whether or not the operation is partially or entirely broken.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract bool IsBroken { get; }
```

##### Property Value
Type:Boolean
## Remarks

---
This property is used in action links to mark the action link as broken if

            any of the repositories are partially broken.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DocumentOperation Class](T_Spotfire_Dxp_Framework_ApplicationModel_DocumentOperation.md)[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)