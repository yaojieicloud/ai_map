# RuntimePropertyT Class

| RuntimePropertyT Class | Spotfire 15.1 API Reference |
| --- | --- |
Holds a value that is lazily computed when accessed.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.DocumentModelRuntimePropertyTNamespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class RuntimeProperty<T>
```

##### Type Parameters
TThe Type of the values held by the runtime property. This must be an immutable type.
The RuntimePropertyT type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Value](P_Spotfire_Dxp_Framework_DocumentModel_RuntimeProperty_1_Value.md) | Returns the cached value of the property, or computes it if no cached value exists. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
A RuntimeProperty should be used to compute values that functionally derived from 

            the persistent state of a[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md). When the value of a RuntimeProperty

            first is accessed, the value is computed by the[StatelessPropertyComputerT](T_Spotfire_Dxp_Framework_DocumentModel_StatelessPropertyComputer_1.md)delegate 

            specified when the RuntimeProperty was created. The value is then cached so that subsequent 

            accesses just return the already computed value. The cached value is kept until the[Trigger](T_Spotfire_Dxp_Framework_DocumentModel_Trigger.md)computed by the[StatelessDependencyDeclarer](T_Spotfire_Dxp_Framework_DocumentModel_StatelessDependencyDeclarer.md)delegate fires.
A RuntimeProperty can be thought of as internally having two states, Invalid and Valid: Invalid This is the initial state. The RuntimeProperty has no value. The PropertyComputerT will be invoked to compute the value when the Value property is accessed and this will set the RuntimeProperty in state Valid. The RuntimeProperty does not generate any event when a property that it depends upon, as defined by the StatelessDependencyDeclarer, is changed. Valid The RuntimeProperty has a cached value which is returned when the Value property is accessed. When a property that the RuntimeProperty depends upon, as defined by the StatelessDependencyDeclarer, is changed, an event is generated, the value is dropped and the RuntimeProperty is set in state Invalid.

To use RuntimeProperties in a class deriving from DocumentNode, follow this pattern: Declare a private readonly RuntimeProperty<TValue> field for each RuntimeProperty, where TValue is the type of the value in the RuntimeProperty. Note that this must be an immutable value. Declare a method private void InitRuntimeProperties(out RuntimeProperty<TValue> myRtp, ...) that has one out parameter for each RuntimeProperty. This method shall call DocumentNode.CreateRuntimeProperty to create a RuntimeProperty object and assign the out parameters. Call the InitRuntimeProperties at the end of each constructor, including the deserialization constructor.

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)