# DocumentNodeCreateRuntimePropertyT Method

| DocumentNodeCreateRuntimePropertyT Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates a[RuntimePropertyT](T_Spotfire_Dxp_Framework_DocumentModel_RuntimeProperty_1.md).Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected void CreateRuntimeProperty<T>( PropertyName propertyName, out RuntimeProperty<T> field, StatelessDependencyDeclarer dependencyDeclarer, StatelessPropertyComputer<T> propertyComputer )
```

##### Parameters
propertyNameType:[Spotfire.Dxp.Framework.DocumentModelPropertyName](T_Spotfire_Dxp_Framework_DocumentModel_PropertyName.md)The name of the property.fieldType:[Spotfire.Dxp.Framework.DocumentModelRuntimeProperty](T_Spotfire_Dxp_Framework_DocumentModel_RuntimeProperty_1.md)TThe field that the[RuntimePropertyT](T_Spotfire_Dxp_Framework_DocumentModel_RuntimeProperty_1.md)will be assigned to. This shall be areadonlyfield.dependencyDeclarerType:[Spotfire.Dxp.Framework.DocumentModelStatelessDependencyDeclarer](T_Spotfire_Dxp_Framework_DocumentModel_StatelessDependencyDeclarer.md)A delegate that declares the properties that the created RuntimeProperty depends on.propertyComputerType:[Spotfire.Dxp.Framework.DocumentModelStatelessPropertyComputer](T_Spotfire_Dxp_Framework_DocumentModel_StatelessPropertyComputer_1.md)TA delegate that computes the value of the RuntimeProperty.
##### Type Parameters
TThe Type of the values held by the runtime property. This must be an immutable type.
## Remarks

---
A runtime property is a property in the document model 

            whose value is computed based on the values of other properties. The value of a runtime

            property is computed when the value is asked for. The result of the computation is kept so that 

            it need not be recomputed if it is needed again.
The value in the runtime property is invalidated (that is cleared) when any property that the runtime node depends on is changed.

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DocumentNode Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)[Spotfire.Dxp.Framework.DocumentModelRuntimePropertyT](T_Spotfire_Dxp_Framework_DocumentModel_RuntimeProperty_1.md)