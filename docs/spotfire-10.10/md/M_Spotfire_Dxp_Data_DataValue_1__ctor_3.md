# DataValueT Constructor (T, Int32, Boolean)

| DataValueT Constructor (T, Int32, Boolean) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |

Note: This API is now obsolete.
Initializes a new instance of the[DataValueT](T_Spotfire_Dxp_Data_DataValue_1.md)class.

            Creates a new, possibly invalid instance.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 10.9Obsolete (compiler warning) in 10.8Obsolete (compiler warning) in 10.7Obsolete (compiler warning) in 10.6Obsolete (compiler warning) in 10.5Obsolete (compiler warning) in 10.4Obsolete (compiler warning) in 10.3Obsolete (compiler warning) in 10.2Obsolete (compiler warning) in 10.1Obsolete (compiler warning) in 10.0Obsolete (compiler warning) in 7.14Obsolete (compiler warning) in 7.13Obsolete (compiler warning) in 7.12Obsolete (compiler warning) in 7.11
## See Also

---

##### Reference
[DataValueT Class](T_Spotfire_Dxp_Data_DataValue_1.md)DataValueT Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)