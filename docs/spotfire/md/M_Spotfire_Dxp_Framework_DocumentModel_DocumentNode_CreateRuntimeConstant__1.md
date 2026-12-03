# DocumentNodeCreateRuntimeConstantT Method

| DocumentNodeCreateRuntimeConstantT Method | Spotfire 15.1 API Reference |
| --- | --- |
Creates a runtime constant. A runtime constant is a property in the document model 

            whose value is computed once when first accessed. The value is then disposed

            along with the[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected void CreateRuntimeConstant<T>( out RuntimeConstant<T> field, PropertyComputer<T> factoryMethod )
```

##### Parameters
fieldType:[Spotfire.Dxp.Framework.DocumentModelRuntimeConstant](T_Spotfire_Dxp_Framework_DocumentModel_RuntimeConstant_1.md)TThe field that the[RuntimeConstantT](T_Spotfire_Dxp_Framework_DocumentModel_RuntimeConstant_1.md)will be assigned to. This shall be areadonlyfield.factoryMethodType:[Spotfire.Dxp.Framework.DocumentModelPropertyComputer](T_Spotfire_Dxp_Framework_DocumentModel_PropertyComputer_1.md)TA delegate that creates the value of the runtime constant.
##### Type Parameters
TThe type of the runtime constant.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DocumentNode Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)