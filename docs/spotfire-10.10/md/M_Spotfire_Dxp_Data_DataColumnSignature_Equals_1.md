# DataColumnSignatureEquals Method (Object)

| DataColumnSignatureEquals Method (Object) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Determines whether the specifiedObjectis equal to the currentObject.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public override bool Equals( Object obj )
```

##### Parameters
objType:SystemObjectTheObjectto compare with the currentObject.
##### Return Value
Type:Booleantrue if the specifiedObjectis equal to the currentObject; otherwise, false.
## Remarks

---
This method does not perform a match but checks if the signature are exactly

            equal. For example if two signature are equal but one has an external name and the other

            does not then they are not considered equal.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataColumnSignature Class](T_Spotfire_Dxp_Data_DataColumnSignature.md)Equals Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)