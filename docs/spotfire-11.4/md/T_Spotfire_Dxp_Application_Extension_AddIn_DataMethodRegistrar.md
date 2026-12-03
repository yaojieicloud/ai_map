# AddInDataMethodRegistrar Class

| AddInDataMethodRegistrar Class | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
This class is used when overriding the[RegisterDataMethods(AddInDataMethodRegistrar)](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterDataMethods.md)method

            to register new data methods (e.g. aggregation methods).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.ExtensionAddInDataMethodRegistrarNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public class DataMethodRegistrar
```

The AddInDataMethodRegistrar type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [Register(CustomAggregationMethod)](M_Spotfire_Dxp_Application_Extension_AddIn_DataMethodRegistrar_Register.md) | Registers a new aggregation method. |
|   | [Register(DataFunctionExpressionFunction)](M_Spotfire_Dxp_Application_Extension_AddIn_DataMethodRegistrar_Register_1.md) | Registers a new expression function. |
|   | [RegisterT(CustomColumnMethodT)](M_Spotfire_Dxp_Application_Extension_AddIn_DataMethodRegistrar_Register__1.md) | Registers a new column method. |
|   | [RegisterT(CustomRowMethodT)](M_Spotfire_Dxp_Application_Extension_AddIn_DataMethodRegistrar_Register__1_1.md) | Registers a new row method. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)