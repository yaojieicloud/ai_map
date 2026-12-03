# DataColumnSignatureEquals Method (DataColumnSignature)

| DataColumnSignatureEquals Method (DataColumnSignature) | Spotfire 15.1 API Reference |
| --- | --- |
Compares a signature instance to another for equality.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool Equals( DataColumnSignature other )
```

##### Parameters
otherType:[Spotfire.Dxp.DataDataColumnSignature](T_Spotfire_Dxp_Data_DataColumnSignature.md)Another column signature instance.
##### Return Value
Type:BooleanTrue if the signatures are equal; otherwise, false.
##### Implements
IEquatableTEquals(T)
## Remarks

---
This method does not perform a match but checks if the signature are exactly

            equal. For example if two signature are equal but one has an external name and the other

            does not then they are not considered equal.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataColumnSignature Class](T_Spotfire_Dxp_Data_DataColumnSignature.md)Equals Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)