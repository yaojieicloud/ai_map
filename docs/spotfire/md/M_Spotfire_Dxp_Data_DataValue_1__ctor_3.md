# DataValueT Constructor (T, Int32, Boolean)

| DataValueT Constructor (T, Int32, Boolean) | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Initializes a new instance of the[DataValueT](T_Spotfire_Dxp_Data_DataValue_1.md)class.

            Creates a new, possibly invalid instance.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use a factory method.")] public DataValue( T value, int index, bool isValid )
```

##### Parameters
valueType:[T](T_Spotfire_Dxp_Data_DataValue_1.md)The valid value, used only if isValid is true.indexType:SystemInt32The index.isValidType:SystemBooleanIndicating whether the value is valid or not.
## Remarks

---
If isValid is false, the value argument will not be used. Instead, the value will

            be set to the default value. This is necessary to maintain an invariant

            of the class: the value property of an invalid data value is always the default

            value of its type.
## Version Information

---

##### 
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[DataValueT Class](T_Spotfire_Dxp_Data_DataValue_1.md)DataValueT Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)