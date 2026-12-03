# DataValueT Constructor (T, Int32, Boolean)

| DataValueT Constructor (T, Int32, Boolean) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |

Note: This API is now obsolete.
Initializes a new instance of the[DataValueT](T_Spotfire_Dxp_Data_DataValue_1.md)class.

            Creates a new, possibly invalid instance.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Obsolete (compiler warning) in 11.4Obsolete (compiler warning) in 11.3Obsolete (compiler warning) in 11.2Obsolete (compiler warning) in 11.1Obsolete (compiler warning) in 11.0Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 7.11
## See Also

---

##### Reference
[DataValueT Class](T_Spotfire_Dxp_Data_DataValue_1.md)DataValueT Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)