# ViewRegistryCreateView Method (Type, Object)

| ViewRegistryCreateView Method (Type, Object) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates and binds a view object of the specifiedviewBaseTypetype to the specifiedmodelobject.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ViewRegistry Class](T_Spotfire_Dxp_Framework_ApplicationModel_ViewRegistry.md)CreateView Overload[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)