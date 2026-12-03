# RuntimeConstantT Class

| RuntimeConstantT Class | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Holds a constant value that is lazily computed when first

            accessed. If the value implements IDisposable, it is disposed when the 

            owning[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)is detached.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.DocumentModelRuntimeConstantTNamespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
[ImmutableAttribute] public sealed class RuntimeConstant<T>
```

##### Type Parameters
T
The RuntimeConstantT type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Value](P_Spotfire_Dxp_Framework_DocumentModel_RuntimeConstant_1_Value.md) | Gets the value. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)