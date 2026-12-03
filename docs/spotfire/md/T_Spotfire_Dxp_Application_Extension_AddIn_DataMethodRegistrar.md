# AddInDataMethodRegistrar Class

| AddInDataMethodRegistrar Class | Spotfire 15.1 API Reference |
| --- | --- |
This class is used when overriding the[RegisterDataMethods(AddInDataMethodRegistrar)](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterDataMethods.md)method

            to register new data methods (e.g. aggregation methods).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.ExtensionAddInDataMethodRegistrarNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)