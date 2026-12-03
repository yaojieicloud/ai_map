# DocumentOperationIsBroken Property

| DocumentOperationIsBroken Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets whether or not the operation is partially or entirely broken.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DocumentOperation Class](T_Spotfire_Dxp_Framework_ApplicationModel_DocumentOperation.md)[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)