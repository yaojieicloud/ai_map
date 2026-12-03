# DocumentOperationIsBroken Property

| DocumentOperationIsBroken Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets whether or not the operation is partially or entirely broken.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DocumentOperation Class](T_Spotfire_Dxp_Framework_ApplicationModel_DocumentOperation.md)[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)