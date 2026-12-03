# ViewRegistryCreateView Method (Type, Object)

| ViewRegistryCreateView Method (Type, Object) | Spotfire 15.1 API Reference |
| --- | --- |
Creates and binds a view object of the specifiedviewBaseTypetype to the specifiedmodelobject.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public Object CreateView( Type viewBaseType, Object model )
```

##### Parameters
viewBaseTypeType:SystemTypeThe view type to search for.

            The returned view's type will be assignable to this type.modelType:SystemObjectThe model object to be bound to the returned view. 

            Its type will be used when searching for the view.

            It will be supplied as the argument to the view's constructor.
##### Return Value
Type:ObjectA view bound tomodel, or null if none is found.

            The returned view's type will be assignable toviewBaseType
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | If the required constructor cannot be found. If the view cannot be constructed for other reasons. |
| Exception | If the view's constructor throws an Exception that exception will be re-thrown. |

## Remarks

---
The View found in the register must have a public constructor taking one 

            argument ofmodeltype.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ViewRegistry Class](T_Spotfire_Dxp_Framework_ApplicationModel_ViewRegistry.md)CreateView Overload[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)