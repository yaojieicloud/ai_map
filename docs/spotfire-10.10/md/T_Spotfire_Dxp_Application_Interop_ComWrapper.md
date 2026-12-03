# ComWrapper Class

| ComWrapper Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Wraps a COM object and provides support for calling late-bound methods on that object.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.InteropComWrapperNamespace:[Spotfire.Dxp.Application.Interop](N_Spotfire_Dxp_Application_Interop.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public class ComWrapper : IDisposable
```

The ComWrapper type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [ComWrapper](M_Spotfire_Dxp_Application_Interop_ComWrapper__ctor.md) | Initializes a new instance of the ComWrapper class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Wrapped](P_Spotfire_Dxp_Application_Interop_ComWrapper_Wrapped.md) | Gets the wrapped COM-object. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Dispose](M_Spotfire_Dxp_Application_Interop_ComWrapper_Dispose.md) | Implements IDisposable. |
|   | [Dispose(Boolean)](M_Spotfire_Dxp_Application_Interop_ComWrapper_Dispose_1.md) | Implements the IDisposable pattern. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [InvokeMethod](M_Spotfire_Dxp_Application_Interop_ComWrapper_InvokeMethod.md) | Invokes the method with the specified methodName on the wrapped COM-object. |
|   | [IsDisposed](M_Spotfire_Dxp_Application_Interop_ComWrapper_IsDisposed.md) | Determines whether this instance is disposed. |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
Inherit this class and add methods that call[InvokeMethod(String, Object)](M_Spotfire_Dxp_Application_Interop_ComWrapper_InvokeMethod.md)to invoke 

            late-bound methods on the wrapped COM object.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Interop Namespace](N_Spotfire_Dxp_Application_Interop.md)